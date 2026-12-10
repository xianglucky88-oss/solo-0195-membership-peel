from .hashing import hashed

def check(layout,key):
    return hashed(layout.salt,key,0)
