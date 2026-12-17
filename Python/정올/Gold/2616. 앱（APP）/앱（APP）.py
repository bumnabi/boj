import sys

input = sys.stdin.readline

N, M = map(int, input().split())
ram = list(map(int, input().split()))
cost = list(map(int, input().split()))

S_COST = sum(cost)
dp = [0] * (S_COST + 1)

cur_sum = 0
for R, C in zip(ram, cost):
    cur_sum += C
    # 현재까지 가능한 최대 비용(cur_sum)부터 C까지만 역순 순회
    for i in range(cur_sum, C - 1, -1):
        if dp[i - C] + R > dp[i]:
            dp[i] = dp[i - C] + R

# 모든 앱을 고려한 뒤, M 이상을 확보하는 최소 비용 탐색
for i in range(S_COST + 1):
    if dp[i] >= M:
        print(i)
        break