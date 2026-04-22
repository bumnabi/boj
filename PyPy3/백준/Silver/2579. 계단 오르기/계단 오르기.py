n = int(input())

dp = [0]*(n+1)
l=[0]*(n+1)
for i in range(1,n+1):
    l[i]=int(input())

dp[1]=l[1]
if n>=2:
    dp[2]=l[1]+l[2]

for i in range(3,n+1):
    dp[i] = max(dp[i-3]+l[i-1]+l[i],dp[i-2]+l[i])
print(dp[-1])