N=int(input())

dp=[0]*(N+1)
dp[1:3]=[2,2]

for i in range(3,N+1):
  if i%2:
    dp[i]=dp[i-1]*2 % 16769023
  else:
    dp[i]=dp[i-1]

print(dp[N])