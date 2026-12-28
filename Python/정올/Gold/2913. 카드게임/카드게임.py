import sys

input = sys.stdin.readline

N = int(input())
L = list(map(int, input().split()))
R = list(map(int, input().split()))

# 남은 카드 개수를 인덱스로 쓰기 위해 뒤집기
L.reverse()
R.reverse()

dp = [[0] * (N + 1) for _ in range(N + 1)]

for i in range(1, N + 1):
  for j in range(1, N + 1):
    if L[i - 1] > R[j - 1]:
      dp[i][j] = dp[i][j - 1] + R[j - 1]
    else:
      dp[i][j] = max(dp[i - 1][j - 1], dp[i - 1][j])

print(dp[N][N])