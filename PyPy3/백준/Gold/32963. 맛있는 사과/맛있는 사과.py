
from bisect import bisect_left as bl
import sys

input = sys.stdin.readline
print = sys.stdout.write

mii = lambda: map(int, input().split())

N, Q = mii()
taste = list(mii())  # t 배열(길이 N)
size  = list(mii())  # s 배열(길이 N)

# (t, s)로 묶어 t 오름차순 정렬
arr = sorted(zip(taste, size))
T = [t for t, _ in arr]
S = [s for _, s in arr]

# 접미 최대값의 "개수" 전처리: cnt_suf[i] = 구간 [i..N-1]에서 최대 s와 같은 사과의 개수
cnt_suf = [0] * N
max_s = -10**18
cnt = 0
for i in range(N - 1, -1, -1):
    si = S[i]
    if max_s < si:
        max_s = si
        cnt = 1
    elif si == max_s:
        cnt += 1
    # si < max_s인 경우, 최대와 개수는 그대로 유지
    cnt_suf[i] = cnt

# 쿼리 처리
for _ in range(Q):
    p = int(input())
    idx = bl(T, p)  # t >= p 가 처음으로 나오는 위치
    if idx >= N:
        print('0\n')
    else:
        print(str(cnt_suf[idx]) + '\n')
