from .fingerprint import fingerprint
from .patch import apply_left

def handoff(left,expected_digest,result):
    after=apply_left(left,result)
    if fingerprint(after)!=expected_digest:
        raise ValueError('patched set does not match remote digest')
    return after
