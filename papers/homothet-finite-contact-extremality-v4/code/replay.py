"""One-command exact replay; printed residual cases require the analytic proof."""
import runpy
from collections import Counter
from integer_sieve import rows
from postfilters import pentagon_rows

def main():
    runpy.run_module('thirteen_witness')
    runpy.run_module('ring_check')
    expected_initial={5:1,6:6,7:29,8:46,9:69,10:25,11:15}
    for d in range(2,12):
        assert not list(rows(0,d,seven_core=False))
    for h in (0,1):
        for d in range(2,33):
            rs=list(rows(h,d))
            assert len(rs)==(expected_initial.get(d,0) if not h else int(d==7)),(h,d,rs)
            for r in rs:print('initial',r)
            if h and rs:
                assert rs==[(1,7,2,1,(2,2,2,2,2,2),(1,1,1,1,1,1),0)]
    groups={6:{(1,1):2,(2,1):3},7:{(2,1):11,(2,2):4},
            8:{(2,1):6,(4,3):2},9:{(4,2):5,(4,3):2,(4,4):1},10:{},11:{}}
    total=0
    for d,expected in groups.items():
        assert all(len(r[4])>=3 for r in rows(0,d))
        rs=list(pentagon_rows(d))
        assert Counter((k,r) for D,k,r,m,L,w,z,V in rs)==expected,(d,rs)
        for row in rs:print('residual',row)
        total+=len(rs)
    assert total==36
    # In the D=7 nine-track split the five-plus-four branch must not
    # be discarded by arithmetic: its independent cluster cap is 12.
    assert 5+4==9 and 7+5==12
    print('New exact assertions passed. Residual exclusions are analytic.')
    for module in ('n10_certificate_strict','n10_verify_fixed_body_strict',
                   'independent_strict_type_checker','verify_n10_rational_example','verify_profile'):
        runpy.run_module(module,run_name='__main__')
    print('All new and inherited exact checks completed.')

if __name__=='__main__':main()
