from hashlib import blake2b

def hashed(salt,key,tag):
    data=key.to_bytes(8,'big')+tag.to_bytes(8,'big')
    return int.from_bytes(blake2b(data,key=salt.to_bytes(8,'big'),digest_size=8).digest(),'big')
