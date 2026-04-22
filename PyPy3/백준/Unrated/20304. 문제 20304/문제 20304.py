import sys
from collections import deque

input = sys.stdin.readline

N = int(input())
M = int(input())
comp = list(map(int, input().split())) if M else []

bitlen = N.bit_length()
dist = [-1] * (N + 1)
dq = deque()

# 다중 시작점 초기화
for x in comp:
    if dist[x] == -1:
        dist[x] = 0
        dq.append(x)

# comp가 비어 있을 수도 있음: 그 경우 아무 제약이 없으니
# 최적은 "유출과의 최소 거리"가 무한대처럼 보이지만
# 문제 정의상 유출이 0개면 모든 비밀번호가 안전하므로
# 최대 최소거리는 실질적으로 "가능한 한 많이 떨어진 값"인데,
# BFS 관점에서는 시작점이 없으니 dist가 전부 -1.
# 이때는 임의의 하나(예: 0)의 dist를 0으로 두고 시작
if not comp:
    dist[0] = 0
    dq.append(0)

# BFS
while dq:
    x = dq.popleft()
    for b in range(bitlen):
        y = x ^ (1 << b)
        if y <= N and dist[y] == -1:
            dist[y] = dist[x] + 1
            dq.append(y)

# 정답: dist의 최댓값
print(max(dist))
