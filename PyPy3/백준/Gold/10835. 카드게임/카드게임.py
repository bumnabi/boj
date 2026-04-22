import sys
sys.setrecursionlimit(10**5)

N=int(input())
L=list(map(int,input().split()))
R=list(map(int,input().split()))
dp=[[-1]*N for _ in range(N)]

def fn(l,r):
    rtn=0
    if not (l<N and r<N): return 0
    if dp[l][r]!=-1: return dp[l][r]

    if L[l]<=R[r]:
        a=fn(l+1,r)
        b=fn(l+1,r+1)
        rtn+=max(a,b)
    else:
        rtn+=R[r]
        rtn+=fn(l,r+1)
    
    dp[l][r]=rtn
    return rtn

print(fn(0,0))