def solve(dp,coins,target):
  for c in coins:
    for j in range(target+1):
      if j-c>=0:
        dp[j] += dp[j-c]

  print(dp[-1])

T=int(input())
for _ in range(T):
  N=int(input())
  coins=list(map(int,input().split()))
  target=int(input())

  dp = [0]*(target+1)
  dp[0]=1
  solve(dp,coins,target)