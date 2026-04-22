#2178 미로 탐색 , 실버 1
from collections import deque
DEBUG = False  

# 탐색 방향 정의
#     ↑ ↓ ← → 
dy = [-1,1,0,0]
dx = [0,0,-1,1]
def bfs(y,x):

    que = deque()
    que.append((y,x))
    visited[y][x] = 1 

    while que:
        y,x = que.popleft()
        if DEBUG: print('bfs',y,x)

        for i in range(4):
            ny = dy[i]+y
            nx = dx[i]+x

            if 0<= nx < m and  0<=ny<n:
                if visited[ny][nx] == 0 and arr[ny][nx]=='1':
                    visited[ny][nx] = visited[y][x] + 1
                    que.append((ny,nx))


# 값 입력 및 종료조건 체크
n,m = map(int,input().split())

arr = []
visited = [ [0]*m for _ in range(n)]
for i in range(n):
    arr.append(list( input() ))

#탐색
bfs(0,0)

if DEBUG: 
    for i in visited:
        print(*i)
#결과 출력
print(visited[n-1][m-1])
