mii=lambda:map(int,input().split()) 

N,K=mii()
arr=[tuple(mii()) for _ in range(K)]

dp=[0]*(N+1)
for i in range(K):
    I,T=arr[i]
    for j in range(N,-1,-1):
        if j-T>=0:
            dp[j] = max(dp[j], dp[j-T]+I)
print(dp[-1])