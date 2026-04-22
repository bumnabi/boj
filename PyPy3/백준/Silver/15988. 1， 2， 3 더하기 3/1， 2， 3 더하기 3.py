dp=[0,1,2,4]
for i in range(4,1000001):
    a=(dp[-3]+dp[-2]+dp[-1])%1000000009
    dp.append(a)

for i in range(int(input())):
    print(dp[int(input())])