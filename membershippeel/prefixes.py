from dataclasses import dataclass

from .hashing import hashed


@dataclass(frozen=True, order=True)
class Prefix:
    """A disjoint prefix of the stable, salted 64-bit partition hash."""

    depth: int = 0
    value: int = 0

    def __post_init__(self):
        if (type(self.depth) is not int or not 0 <= self.depth <= 64
                or type(self.value) is not int or not 0 <= self.value < 1 << self.depth):
            raise ValueError('invalid partition prefix')

    def contains(self, salt, key):
        return hashed(salt, key, 0xFACE) >> (64 - self.depth) == self.value

    def children(self):
        return Prefix(self.depth + 1, self.value * 2), Prefix(self.depth + 1, self.value * 2 + 1)

    def split(self, salt, keys):
        left, right = self.children()
        a, b = [], []
        for key in keys:
            (a if left.contains(salt, key) else b).append(key)
        return (left, tuple(a)), (right, tuple(b))
