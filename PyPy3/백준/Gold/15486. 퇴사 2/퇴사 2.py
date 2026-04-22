import sys
input=sys.stdin.readline

N=int(input())
dp=[0]*(N+1)
best=0
for i in range(1,N+1):
    t,p=map(int,input().split())
    ni=i+t-1

    if ni<=N:
        dp[ni]=max(best+p,dp[ni])
    best=max(best,dp[i])
print(best)