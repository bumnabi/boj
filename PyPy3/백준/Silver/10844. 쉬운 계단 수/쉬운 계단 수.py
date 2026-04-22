MAX=101
dp=[ [0]* 10 for _ in range(MAX)]
dp[1] = [0,1,1,1,1,1,1,1,1,1]

for j in range(2,MAX):
    for i in range(0,10):
        if i==0:
            dp[j][0]=dp[j-1][1]
        elif i==9:
            dp[j][9]=dp[j-1][8]
        else:
            dp[j][i]=dp[j-1][i-1]+dp[j-1][i+1]

n=int(input())
print(sum(dp[n])%1000000000)