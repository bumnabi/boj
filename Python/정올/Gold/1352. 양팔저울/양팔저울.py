import sys
input = sys.stdin.readline

# 1. 입력 처리
N = int(input())
weights = list(map(int, input().split()))
M = int(input())
queries = list(map(int, input().split()))

max_weight = sum(weights)

# dp[i][w]: i번째 추까지 사용했을 때 무게 w를 측정할 수 있는지 여부
dp = [[False] * (max_weight + 1) for _ in range(N + 1)]
dp[0][0] = True

# 2. DP 테이블 채우기 (현재까지 고려한 추들의 누적합까지만 탐색)
prefix_sum = 0
for i in range(N):
    cur_w = weights[i]
    for w in range(prefix_sum + 1):
        if dp[i][w]:
            dp[i + 1][w] = True                  # 추를 사용하지 않음
            dp[i + 1][w + cur_w] = True          # 구슬 반대편에 올림
            dp[i + 1][abs(w - cur_w)] = True     # 구슬과 같은 편에 올림
    prefix_sum += cur_w  # 다음 단계를 위해 현재 추 무게를 누적합에 반영

# 3. 구슬 무게 확인 및 출력
ans = ['Y' if q <= max_weight and dp[N][q] else 'N' for q in queries]
print(*ans)