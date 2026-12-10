from hashlib import sha256
from .identifiers import keys

def fingerprint(values):
    digest=sha256()
    for key in sorted(keys(values)):
        digest.update(key.to_bytes(8,'big'))
    return digest.hexdigest()
