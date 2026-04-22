import sys
import bisect

input = sys.stdin.readline

n, q = map(int, input().split())
X_raw = list(map(int, input().split()))

# X 정렬 + 원래 인덱스 정보 유지
X_sorted = sorted(X_raw)
X = [0] + X_sorted  # 1-based index
P = [0] * (n + 1)

# 누적합 계산
for i in range(1, n + 1):
    P[i] = P[i - 1] + X[i]

def get_cost(i, j, k):
    left_cost = (k - i + 1) * X[k] - (P[k] - P[i - 1])
    right_cost = (P[j] - P[k - 1]) - (j - k + 1) * X[k]
    return left_cost + right_cost

# 질의 처리
for _ in range(q):
    l, r = map(int, input().split())

    lo = bisect.bisect_left(X, l, 1)  # 1-based index
    hi = bisect.bisect_right(X, r, 1) - 1

    if lo > hi:
        print(0)
    else:
        mid = (lo + hi) // 2
        min_stress = get_cost(lo, hi, mid)
        max_stress = max(get_cost(lo, hi, lo), get_cost(lo, hi, hi))
        print(max_stress - min_stress)
