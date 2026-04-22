T=int(input())
N=int(input())
coins=(tuple(map(int,input().split())) for _ in range(N))
dp=[[0]*(T+1) for _ in range(N+1)]
dp[0][0]=1

for i,(c,cnt) in enumerate(coins):
  for j in range(T+1):
    dp[i+1][j]=dp[i][j]
    for k in range(1,cnt+1):
      v=j-k*c
      if v<0: continue
      dp[i+1][j]+=dp[i][v]

print(dp[-1][-1])