from dataclasses import dataclass
from heapq import heappop, heappush

from .decode import decode
from .difference import difference
from .encoding import encode
from .exact import exact
from .fingerprint import fingerprint
from .handoff import handoff
from .identifiers import keys
from .prefixes import Prefix
from .result import Difference


@dataclass(frozen=True)
class Reconciliation:
    status: str
    patch: Difference | None
    partitions: tuple
    outstanding: tuple
    cells: int
    revealed: int


def _sketch_patch(local, layout, offer, size, digest):
    if offer.size != size or offer.digest != digest or offer.sketch.layout != layout:
        raise ValueError('remote sketch disagrees with partition metadata')
    report = decode(difference(encode(layout, local), offer.sketch))
    if report.complete:
        try:
            remote_keys = handoff(local, digest, report)
        except ValueError:
            return None
        if len(remote_keys) == size and all(offer.prefix.contains(layout.salt, key) for key in remote_keys):
            return report
    return None


def adaptive_reconcile(layout, local, remote, *, cell_budget=10_000, reveal_budget=0, max_depth=12, requests=256):
    """Resolve a digest-pinned root via matching, peeling, bisection or exact leaf disclosure."""
    caps = (cell_budget, reveal_budget, max_depth, requests)
    if any(type(value) is not int or value < 0 for value in caps) or max_depth > 64:
        raise ValueError('invalid reconciliation limits')
    local = keys(local)
    root = Prefix()
    root_size, root_digest = remote.digest(root)
    frontier = [(-len(local), root, tuple(sorted(local)))]
    resolved, outstanding, deletions, additions = [], [], [], []
    cells = revealed = peel_steps = 0
    while frontier and requests:
        requests -= 1
        _, prefix, here = heappop(frontier)
        size, digest = (root_size, root_digest) if prefix == root else remote.digest(prefix)
        if size == len(here) and digest == fingerprint(here):
            resolved.append((prefix, 'digest'))
            continue
        if cells + layout.width <= cell_budget:
            cells += layout.width
            offer = remote.offer(prefix)
            if offer.prefix != prefix:
                raise ValueError('remote sketch names a different partition')
            report = _sketch_patch(here, layout, offer, size, digest)
            if report is not None:
                resolved.append((prefix, 'peel'))
                deletions.extend(report.left)
                additions.extend(report.right)
                peel_steps += report.steps
                continue
        if prefix.depth < max_depth:
            for child, batch in prefix.split(layout.salt, here):
                heappush(frontier, (-len(batch), child, batch))
        elif size <= reveal_budget - revealed:
            disclosed = tuple(remote.reveal(prefix, reveal_budget - revealed))
            if (len(disclosed) != size or len(set(disclosed)) != size or fingerprint(disclosed) != digest
                    or any(not prefix.contains(layout.salt, key) for key in disclosed)):
                raise ValueError('remote disclosure disagrees with partition metadata')
            revealed += size
            removed, added = exact(here, disclosed)
            deletions.extend(removed)
            additions.extend(added)
            resolved.append((prefix, 'exact'))
        else:
            outstanding.append(prefix)
    outstanding.extend(prefix for _, prefix, _ in frontier)
    if outstanding:
        return Reconciliation('incomplete', None, tuple(resolved), tuple(sorted(outstanding)), cells, revealed)
    patch = Difference(tuple(sorted(deletions)), tuple(sorted(additions)), 0, peel_steps, 'complete')
    if len(handoff(local, root_digest, patch)) != root_size:
        raise ValueError('reconciled root cardinality changed during the session')
    return Reconciliation('complete', patch, tuple(resolved), (), cells, revealed)
