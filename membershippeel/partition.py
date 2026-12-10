from .hashing import hashed
from .identifiers import keys

def partition(ids,count,salt=0):
    if type(count) is not int or count<1:
        raise ValueError('positive partition count required')
    buckets=[[] for _ in range(count)]
    for key in sorted(keys(ids)):
        buckets[hashed(salt,key,0xFACE)%count].append(key)
    return tuple(tuple(bucket) for bucket in buckets)
