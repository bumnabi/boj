import sys
input = sys.stdin.readline

# 1. 입력 처리
N = int(input())
weights = list(map(int, input().split()))
M = int(input())
queries = list(map(int, input().split()))

# 추들로 만들 수 있는 최대 무게
max_weight = sum(weights)

# dp[i][w]: i번째 추까지 사용했을 때 무게 w를 측정할 수 있는지 여부
dp = [[False] * (max_weight + 1) for _ in range(N + 1)]
dp[0][0] = True  # 추를 하나도 사용하지 않으면 0g 측정 가능

# 2. DP 테이블 채우기
for i in range(N):
    cur_w = weights[i]
    for w in range(max_weight + 1):
        if dp[i][w]:
            dp[i + 1][w] = True                     # 추를 사용하지 않음
            dp[i + 1][w + cur_w] = True             # 구슬 반대편에 올림
            dp[i + 1][abs(w - cur_w)] = True        # 구슬과 같은 편에 올림

# 3. 구슬 무게 확인 및 출력
ans = []
for q in queries:
    if q <= max_weight and dp[N][q]:
        ans.append('Y')
    else:
        ans.append('N')

print(*ans)