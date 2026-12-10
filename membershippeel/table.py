from dataclasses import dataclass

@dataclass(frozen=True)
class Sketch:
    layout: object
    cells: tuple

    def __post_init__(self):
        if len(self.cells)!=self.layout.width:
            raise ValueError('cell count disagrees with layout')
