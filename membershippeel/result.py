from dataclasses import dataclass

@dataclass(frozen=True)
class Difference:
    left: tuple
    right: tuple
    remaining: int
    steps: int
    state: str

    @property
    def complete(self):
        return self.state=='complete'
