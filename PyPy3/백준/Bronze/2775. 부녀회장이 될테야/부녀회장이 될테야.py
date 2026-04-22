dp=[[0]*15 for _ in range(15)]
dp[0]=list(range(15))

for k in range(1,15):
    for n in range(1,15):
        dp[k][n]=dp[k][n-1]+dp[k-1][n]

a = int(input())
for i in range(a):
    k = int(input()) #층
    n = int(input()) #호
    print(dp[k][n])