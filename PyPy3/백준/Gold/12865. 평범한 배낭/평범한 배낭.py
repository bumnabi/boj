N, K = map(int, input().split())
dp = [0] * (K+1)
item=[tuple(map(int,input().split())) for _ in range(N)]
for n,(w,v) in enumerate(item):
    for k in range(K,0,-1):
        if 0 <= k-w: 
            dp[k] = max(dp[k-w] + v, dp[k])
print(dp[K])