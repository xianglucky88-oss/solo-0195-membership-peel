from dataclasses import dataclass

@dataclass(frozen=True)
class Cell:
    count: int=0
    key: int=0
    check: int=0

    @property
    def empty(self):
        return self.count==self.key==self.check==0
