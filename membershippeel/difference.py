from .cell import Cell
from .table import Sketch

def difference(left,right):
    if left.layout!=right.layout:
        raise ValueError('sketch layouts differ')
    return Sketch(left.layout,tuple(Cell(a.count-b.count,a.key^b.key,a.check^b.check) for a,b in zip(left.cells,right.cells,strict=True)))
