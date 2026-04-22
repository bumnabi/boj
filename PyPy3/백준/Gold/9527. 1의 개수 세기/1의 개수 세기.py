from math import log2

def f(n):
    rtn=0
    n+=1
    x=int(log2(n))+1

    for i in range(1,x+1):
        mok=(n//(2**i))*(2**(i-1))
        remain = max(0,n%(2**i)-2**(i-1))
        rtn = rtn + mok + remain

    return rtn

A,B=map(int,input().split())
print( f(B)-f(A-1) )