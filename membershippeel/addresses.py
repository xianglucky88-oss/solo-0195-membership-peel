from .hashing import hashed

def addresses(layout,key):
    used=set()
    for tag in range(1,layout.degree+1):
        slot=hashed(layout.salt,key,tag)%layout.width
        while slot in used:
            slot=(slot+1)%layout.width
        used.add(slot)
        yield slot
