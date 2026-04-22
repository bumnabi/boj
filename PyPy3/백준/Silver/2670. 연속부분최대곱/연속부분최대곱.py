N = int(input())
arr = list(float(input()) for _ in range(N))
dp=[0]*N
dp[0]=arr[0]
for i in range(1, N):
    dp[i] = max(arr[i], arr[i] * dp[i - 1])

print(f'{max(dp):.3f}')