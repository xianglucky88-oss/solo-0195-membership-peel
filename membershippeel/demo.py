from .advanced_demo import (
    resolve_sketch_patch,
    exact_leaf_disclosure,
    halt_incomplete_patch,
    reconcile_digest_only,
)
from .balance import balance
from .difference import difference
from .encoding import encode
from .fingerprint import fingerprint
from .handoff import handoff
from .reconcile import reconcile
from .resilience import residual_if_erased
from .retry import retry
from .setup import Layout
from .sharded import sharded
from .sizing import candidates
from .telemetry import occupancy
from .trials import trials
from .verification import verify as audit

L=Layout(96,salt=26)
A=(0,1,7,9,255,255)
B=(0,2,7,8,9)

def subtract():
    sketch=difference(encode(L,A),encode(L,B))
    assert balance(sketch)==0
    return occupancy(sketch)

def peel():
    report=reconcile(L,A,B)
    assert (report.left,report.right)==((1,255),(2,8))
    return report

def failure():
    budget=reconcile(L,A,B,0)
    assert budget.state=='budget' and not budget.left and not budget.right
    assert not audit(A,B,residual_if_erased(L,A,B,range(L.width)))
    return budget.state

def partition():
    report=sharded(L,A,B,5)
    assert audit(A,B,report)
    return report

def verify():
    after=handoff(A,fingerprint(B),reconcile(L,A,B))
    assert after==set(B)
    return len(after)

def size():
    layouts=list(candidates([3,96],[26]))
    assert [s for _,s in trials(layouts,A,B)]==[False,True]
    assert len(retry(layouts,A,B))==2
    return layouts


WORKFLOWS = {
    'resolve_sketch_patch': resolve_sketch_patch,
    'exact_leaf_disclosure': exact_leaf_disclosure,
    'halt_incomplete_patch': halt_incomplete_patch,
    'reconcile_digest_only': reconcile_digest_only,

    'subtract': subtract,
    'peel': peel,
    'failure': failure,
    'partition': partition,
    'verify': verify,
    'size': size,
}


def main():
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('workflow', choices=tuple(WORKFLOWS) + ('all',))
    args = parser.parse_args()
    selected = WORKFLOWS if args.workflow == 'all' else (args.workflow,)
    for name in selected:
        WORKFLOWS[name]()
        print(f'OK {name}')


if __name__ == '__main__':
    main()
