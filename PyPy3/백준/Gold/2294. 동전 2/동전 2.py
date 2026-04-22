def get_coin_min_cnt(n):
    for x in range(1,n+1):
        for coin in coins:
            if x-coin>=0 and dp[x]>dp[x-coin]+1:
                dp[x]=dp[x-coin]+1

N,K=map(int,input().split())
coins=[int(input()) for _ in range(N)]

dp=[100000]*(K+1)
dp[0]=0
get_coin_min_cnt(K)
print( -1 if dp[K]==100000 else dp[K])