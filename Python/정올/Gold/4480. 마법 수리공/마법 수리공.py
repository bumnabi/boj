N,M,K=map(int,input().split())
cost=list(map(int,input().split()))

dp={K:0}

for i,v in enumerate(cost):
    new_dp={}
    for k in dp:
        if k-v>=0:
            new_dp[k-v]=max(new_dp.get(k-v, 0), dp[k]+v)

        new_dp[k+M]=max(new_dp.get(k+M, 0), dp[k])

    dp=new_dp

print(max(dp.values()))