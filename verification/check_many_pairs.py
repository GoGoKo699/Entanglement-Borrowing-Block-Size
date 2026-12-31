from itertools import product
from math import sqrt
for b in range(1,8):
    d=2**b
    rank=d-1
    F=.5*.5*rank/d
    assert F>=.125
for p in ([.5,.3,.2],[.7,.1,.1,.1]):
    for m in range(1,5):
        q=[x/2**m for x in p for _ in range(2**m)]
        r=list(p)+[0]*(len(q)-len(p))
        a=sum(sqrt(x*y) for x,y in zip(q,r))
        for k in range(1,len(q)):
            assert a<=sqrt(sum(q[:k]))+sqrt(sum(r[k:]))+1e-12
print("Full withdrawals and every finite prefix split passed")
