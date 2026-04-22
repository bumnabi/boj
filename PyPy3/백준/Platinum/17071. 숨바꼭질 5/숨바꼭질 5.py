# 동생은 정해진 시간에 정해진 위치를 이동한다. 
# 해당 시간 및 장소에 언니가 도착할 수 있는지 판단해야 한다.
# 언니는 최소 몇번만에 어떤 위치를 갈수 있는지 bfs 알고리즘으로 판단가능하다.
# +1,-1 연산을 사용하면 최소시간에 +2,+4 시간에 해당 위치에 다시 올수 있다. 
# 한칸 앞으로 갔다가 뒤로 다시 오면 2초 뒤에는 해당 위치에 다시 올수 있기 때문이다.
# 그래서 홀수시간, 짝수시간으로 구분하여 해당 위치에 언니가 올수 있는 
# 최소 시간을 구하고, 동생이 같은 위치에 오는 시간 비교를 통해서 만날 수 있는지플 판단한다.
from collections import deque

def solve(N, K):
    if N == K: return 0
    visited = [[-1] * 2 for _ in range(MAX + 1)]  # visited[pos][t % 2]
    Q = deque()
    Q.append((N, 0))
    visited[N][0] = 0

    while Q:
        pos, t = Q.popleft()
        for np in (pos - 1, pos + 1, pos * 2):
            nt=t+1
            if 0 <= np <= MAX and visited[np][nt % 2] == -1:
                visited[np][nt % 2] = nt
                Q.append((np, nt))

    for time in range(MAX):
        K+=time
        if K > MAX: break
        if visited[K][time % 2] != -1 and visited[K][time % 2] <= time:
            return time
    return -1

N, K = map(int, input().split())
MAX = 500000
print(solve(N, K))