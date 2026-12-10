from .merge import merge
from .partition import partition
from .reconcile import reconcile

def sharded(layout,left,right,count):
    pairs=zip(partition(left,count,layout.salt),partition(right,count,layout.salt),strict=True)
    return merge(tuple(reconcile(layout,a,b) for a,b in pairs))
