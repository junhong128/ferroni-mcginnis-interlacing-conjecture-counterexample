from math import comb
from fractions import Fraction
def numerator(c,k):
    E=[];H=[]
    for t in range(len(c)):
        p=[1]+[0]*(k*t)
        for a in c:
            q=[];r=0
            for j,v in enumerate(p):
                r+=v
                if j>a*t:r-=p[j-1-a*t]
                q.append(r)
            p=q
        E.append(p[-1])
        H.append(sum((-1)**j*comb(len(c),j)*E[t-j] for j in range(t+1)))
    while not H[-1]:H.pop()
    return H
for r in range(6,13):
    A=numerator([1]*(2*r)+[2],r+1);B=numerator([1]*(2*r+2),r+1)
    assert len(B)==len(A)+1==2*r+1 and A[-1]==B[-1]==1 and A[-2]>B[-2]
    print(r,A[-2],B[-2])
    if r==6:
        for p,points in [(A,'-3000 -80 -10 -5 -2 -9/10 -2/5 -1/10 -3/50 -1/100 0'),(B,'-3000 -100 -20 -7 -2 -1 -7/10 -3/10 -1/10 -1/25 -7/1000 0')]:
            print(p)
            sign=(-1)**(len(p)-1)
            assert len(points.split())==len(p)-1
            for s in points.split():
                sign=-sign
                assert sign*sum(a*Fraction(s)**i for i,a in enumerate(p))>0
