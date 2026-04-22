dp = [0, 1, 1]

for i in range(3, 101):
    dp.append(dp[i-2] + dp[i-3])

T = int(input())
for _ in range(T):
    print(dp[int(input())])