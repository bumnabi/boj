import sys
input = sys.stdin.readline

N, K = map(int, input().split())
A = list(map(int, input().split()))

# 값 범위가 100000 이하라서 리스트로 충분 (불확실하면 dict 사용)
MAXV = 100000
cnt = [0]*(MAXV+1)

ans = 0
l = 0
for r in range(N):
    x = A[r]
    cnt[x] += 1

    # x가 K 초과면 왼쪽을 줄여서 조건 만족시킴
    while cnt[x] > K:
        cnt[A[l]] -= 1
        l += 1

    # [l..r]는 유효 구간
    if r - l + 1 > ans:
        ans = r - l + 1

print(ans)
