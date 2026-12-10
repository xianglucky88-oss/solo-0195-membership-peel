from dataclasses import dataclass

@dataclass(frozen=True)
class Layout:
    width: int
    degree: int=3
    salt: int=0

    def __post_init__(self):
        if any(type(x) is not int for x in (self.width,self.degree,self.salt)) or not 1 <= self.degree <= self.width or self.width>1_000_000 or not 0<=self.salt<2**64:
            raise ValueError('invalid sketch layout')
