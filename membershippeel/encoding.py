from .cell import Cell
from .change import change
from .identifiers import keys
from .table import Sketch

def encode(layout,ids):
    cells=[Cell()]*layout.width
    for key in keys(ids):
        for _ in change(cells,layout,key,1):
            pass
    return Sketch(layout,tuple(cells))
