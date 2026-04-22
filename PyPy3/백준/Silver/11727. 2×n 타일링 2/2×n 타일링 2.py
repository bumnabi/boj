dp=[0,1,3]
for i in range(3,1001):
    dp.append( dp[-1]+dp[-2]*2)

print(dp[int(input())]%10007)