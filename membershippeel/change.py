from .addresses import addresses
from .cell import Cell
from .checksum import check

def change(cells,layout,key,sign):
    digest=check(layout,key)
    for i in addresses(layout,key):
        prior=cells[i]
        cells[i]=Cell(prior.count+sign,prior.key^key,prior.check^digest)
        yield i
