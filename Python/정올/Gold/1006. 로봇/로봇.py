from collections import deque

r, c = map(int, input().split())
m = [list(map(int, input().split())) for i in range(r)]
s = list(map(lambda x: int(x) - 1, input().split()))
e = tuple(map(lambda x: int(x) - 1, input().split()))

q = deque()
q.append(s + [0])
v = [[[False] * c for i in range(r)] for j in range(4)]
v[s[2]][s[0]][s[1]] = True  # 시작 지점 방문 처리

while q:
    y, x, d, t = q.popleft()
    if y == e[0] and x == e[1] and d == e[2]:
        print(t)
        break
    for nd in (d, 3 - (d // 2 * 2), 3 - (d // 2 * 2) - 1):
        if nd == d:
            if not d // 2:
                ny = y
                b = 1 if not d % 2 else -1
                for i in range(1, 4):
                    nx = x + i * b
                    # 1) 범위 밖이거나 벽이면 즉시 중단
                    if not (0 <= nx < c) or m[ny][nx]:
                        break
                    # 2) 미방문 칸일 때만 큐에 추가 (이미 방문했어도 다음 i 진행)
                    if not v[nd][ny][nx]:
                        q.append((ny, nx, nd, t + 1))
                        v[nd][ny][nx] = True
            else:
                nx = x
                b = 1 if not d % 2 else -1
                for i in range(1, 4):
                    ny = y + i * b
                    # 1) 범위 밖이거나 벽이면 즉시 중단
                    if not (0 <= ny < r) or m[ny][nx]:
                        break
                    # 2) 미방문 칸일 때만 큐에 추가
                    if not v[nd][ny][nx]:
                        q.append((ny, nx, nd, t + 1))
                        v[nd][ny][nx] = True
        else:
            ny, nx = y, x
            if not v[nd][ny][nx]:
                q.append((ny, nx, nd, t + 1))
                v[nd][ny][nx] = True