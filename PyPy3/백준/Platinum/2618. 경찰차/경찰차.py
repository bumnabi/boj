import sys
from array import array
#sys.setrecursionlimit(1_000_000)
read = sys.stdin.readline

# 입력
N = int(read().strip())
W = int(read().strip())
Y = [0]*(W+1)  # 사건 좌표를 튜플 대신 분리 저장(메모리 절약)
X = [0]*(W+1)
for i in range(1, W+1):
    y, x = map(int, read().split())
    Y[i] = y; X[i] = x

# 유틸
def dist1(i, k):
    # 1번차가 i에서 k로 가는 맨해튼 거리 (i==0이면 (1,1)에서)
    if i == 0:
        return abs(1 - Y[k]) + abs(1 - X[k])
    return abs(Y[i] - Y[k]) + abs(X[i] - X[k])

def dist2(j, k):
    # 2번차가 j에서 k로 가는 맨해튼 거리 (j==0이면 (N,N)에서)
    if j == 0:
        return abs(N - Y[k]) + abs(N - X[k])
    return abs(Y[j] - Y[k]) + abs(X[j] - X[k])

M = W + 1                       # 열(= j 축) 길이
SIZE = (W + 1) * (W + 1)
dp = array('i', [-1]) * SIZE    # dp[i][j]를 납작화: dp[i*M + j]

def solve(i, j):
    k = (i if i > j else j) + 1
    if k > W:
        return 0
    idx = i * M + j
    v = dp[idx]
    if v != -1:
        return v
    c1 = dist1(i, k) + solve(k, j)  # 1번차가 k 처리
    c2 = dist2(j, k) + solve(i, k)  # 2번차가 k 처리
    v = c1 if c1 <= c2 else c2
    dp[idx] = v
    return v

# 최소 이동거리
ans = solve(0, 0)
print(ans)

# 경로 복원: dp 값 재활용하여 매 스텝 비교
i = j = 0
for _ in range(W):
    k = (i if i > j else j) + 1
    c1 = dist1(i, k) + solve(k, j)
    c2 = dist2(j, k) + solve(i, k)
    if c1 <= c2:
        print(1)
        i = k
    else:
        print(2)
        j = k
