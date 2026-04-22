#prefix sum의 나머지가 같은 두 지점 사이 구간합은 M으로 나누어떨어진다는 성질을 이용

import sys
input = sys.stdin.readline

N, M = map(int, input().split())
A = list(map(int, input().split()))

cnt = [0]*M     # cnt[r] = 누적합 나머지가 r인 개수
s = 0
for x in A:
    s = (s + x) % M
    cnt[s] += 1

# 같은 나머지에서 2개 고르는 조합 수를 모두 합침
ans = 0
for c in cnt:
    if c >= 2:
        ans += c*(c-1)//2

# 누적합 자체가 0인 경우(처음부터 i까지)가 추가로 cnt[0]개 존재
ans += cnt[0]

print(ans)
