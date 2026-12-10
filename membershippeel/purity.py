from .addresses import addresses
from .checksum import check

def pure(layout,cell,index):
    return abs(cell.count)==1 and 0<=cell.key<2**64 and cell.check==check(layout,cell.key) and index in addresses(layout,cell.key)
