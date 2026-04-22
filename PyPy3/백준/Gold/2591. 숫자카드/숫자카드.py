s=input().strip()
N=len(s)
dp=[0]*(N+1)
dp[0]=1
for i in range(1,N+1):
    if s[i-1]!='0': dp[i]=dp[i-1]
    if i>=2 and s[i-2]!='0' and int(s[i-2:i])<=34:
        dp[i] += dp[i-2]

print(dp[N])