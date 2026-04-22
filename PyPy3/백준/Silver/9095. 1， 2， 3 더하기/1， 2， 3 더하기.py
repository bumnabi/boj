dp=[0,1,2,4]
for i in range(10):
    dp.append(sum(dp[-3:]))

n=int(input())
for i in range(n):
    print(dp[int(input())])