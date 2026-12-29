#!/usr/bin/env python3
"""Count the product labels by integer convolutions."""
from math import sqrt
from fractions import Fraction

def test(b,K):
    a=[1]
    for j in range(K):
        shifts=list(range(b)) if j<3 else [0,b]
        c=[0]*(len(a)+max(shifts))
        for h in shifts:
            for i,v in enumerate(a):
                c[i+h]+=v
        a=c
    A=sum(a)
    assert A==2**(K-3)*b**3
    good=[s for s in range(2,len(a)) if 0<a[s-2]<=2*a[s]]
    assert all((a[s]<<s)>=(a[s-2]<<(s-1)) for s in good)
    loss=1-sum(sqrt(a[s]*a[s-2])/A for s in good)**2
    scaled=loss*K*b*b
    i=next(i for i in range(1,len(a)) if a[i]<a[i-1])
    print(b,K,scaled,i,Fraction(a[i-1],a[i]))
    assert scaled>0
    if b==8 and K==16:
        assert i==64 and Fraction(a[i-1],a[i])==Fraction(256,255)
        assert abs(scaled-4.73)<.02
for b,k in [(4,8),(8,16),(16,32),(64,64)]:
    test(b,k)
