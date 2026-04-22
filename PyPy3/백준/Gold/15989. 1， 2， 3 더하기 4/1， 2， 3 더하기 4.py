MAX=10001
dp=[ [0]*MAX for _ in range(4)]
dp[0][0]=1

for coin in range(1,4):
    for x in range(MAX):
        dp[coin][x]=dp[coin-1][x]
        if x-coin>=0:
            dp[coin][x]+=dp[coin][x-coin]

for _ in range(int(input())):
    print(dp[3][int(input())])