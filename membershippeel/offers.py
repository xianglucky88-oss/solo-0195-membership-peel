from dataclasses import dataclass, field

from .encoding import encode
from .fingerprint import fingerprint
from .identifiers import keys
from .prefixes import Prefix
from .table import Sketch


@dataclass(frozen=True)
class Offer:
    prefix: Prefix
    size: int
    digest: str
    sketch: Sketch


@dataclass
class Catalog:
    """Local reference endpoint with partition materialization on demand."""

    ids: object
    layout: object
    _partitions: dict = field(init=False, repr=False)

    def __post_init__(self):
        self.ids = keys(self.ids)
        self._partitions = {Prefix(): tuple(sorted(self.ids))}

    def _partition(self, prefix):
        if prefix not in self._partitions:
            parent = Prefix(prefix.depth - 1, prefix.value // 2)
            self._partitions.update(parent.split(self.layout.salt, self._partition(parent)))
        return self._partitions[prefix]

    def digest(self, prefix):
        rows = self._partition(prefix)
        return len(rows), fingerprint(rows)

    def offer(self, prefix):
        rows = self._partition(prefix)
        return Offer(prefix, len(rows), fingerprint(rows), encode(self.layout, rows))

    def reveal(self, prefix, budget):
        rows = self._partition(prefix)
        if len(rows) > budget:
            raise ValueError('remote disclosure exceeds remaining identifier budget')
        return rows
