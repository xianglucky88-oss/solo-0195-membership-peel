from .decode import decode
from .difference import difference
from .encoding import encode

def residual_if_erased(layout,left,right,slots):
    from .cell import Cell
    from .table import Sketch
    sketch=difference(encode(layout,left),encode(layout,right))
    removed=set(slots)
    if not removed<=set(range(layout.width)):
        raise ValueError('slot outside layout')
    # For offline experiments only. Results still require membership verification.
    damaged=Sketch(layout,tuple(Cell() if i in removed else cell for i,cell in enumerate(sketch.cells)))
    return decode(damaged)
