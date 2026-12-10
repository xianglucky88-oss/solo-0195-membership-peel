"""Runnable checks for the advanced algorithm workflows."""

from .handoff import handoff
from .offers import Catalog
from .prefixes import Prefix
from .range_session import adaptive_reconcile
from .setup import Layout
from .verification import verify


def resolve_sketch_patch():
    layout = Layout(32)
    local, remote = (1, 2, 3), (2, 3, 4)
    catalog = Catalog(remote, layout)
    result = adaptive_reconcile(layout, local, catalog, cell_budget=32)
    assert result.partitions == ((Prefix(), 'peel'),) and verify(local, remote, result.patch)
    assert handoff(local, catalog.digest(Prefix())[1], result.patch) == frozenset(remote)


def exact_leaf_disclosure():
    layout = Layout(2, 2)
    local, remote = tuple(range(8)), tuple(range(4, 12))
    catalog = Catalog(remote, layout)
    result = adaptive_reconcile(layout, local, catalog, cell_budget=2, reveal_budget=8, max_depth=3)
    assert result.status == 'complete' and verify(local, remote, result.patch)
    assert result.cells == 2 and 0 < result.revealed <= 8 and any(mode == 'exact' for _, mode in result.partitions)


def halt_incomplete_patch():
    layout = Layout(3)
    result = adaptive_reconcile(layout, range(8), Catalog(range(8, 16), layout), cell_budget=0, reveal_budget=0, max_depth=2, requests=2)
    assert result.status == 'incomplete' and result.patch is None and result.outstanding


def reconcile_digest_only():
    layout = Layout(3)
    ids = (1, 5, 10)
    result = adaptive_reconcile(layout, ids, Catalog(ids, layout), cell_budget=0, max_depth=0)
    assert result.partitions == ((Prefix(), 'digest'),) and result.cells == result.revealed == 0
    assert verify(ids, ids, result.patch)
