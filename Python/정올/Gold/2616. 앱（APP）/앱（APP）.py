N,M=map(int,input().split())
ram=list(map(int,input().split()))
cost=list(map(int,input().split()))

S_COST=sum(cost)
dp=[0]*(S_COST+1)

ans=10**10
for R,C in zip(ram,cost):
    for i in range(S_COST,-1,-1):
        if i-C>=0:
            dp[i]= max(dp[i-C]+R,dp[i])
        if dp[i]>=M:
            ans=min(ans,i)

print(ans)
