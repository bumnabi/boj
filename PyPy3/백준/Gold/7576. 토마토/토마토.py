#7576 토마토,골드 5
from collections import deque
DEBUG = False 

#입력 및 전역변수 초기화 
arr = []
dy = (-1,1,0,0)
dx = (0,0,-1,1)

w,h = map(int,input().split())
# visited = [ [-2]*w for _ in range(h)]

for i in range(h):
    arr.append( list(map(int, input().split())) )

if DEBUG: print(arr)

# dfs 탐색 : return 값은 days의 최대값
def bfs():
    
    que = deque()

    #잘익은 토마토들은 우선적으로 que에 추가한다
    for y in range(h):
        for x in range(w):
            # 잘익은 토마토 추가
            if arr[y][x] == 1:
                que.append((y,x))

    days = 0 
    while que:
        y,x = que.popleft()
        if DEBUG: print('bfs ',y,x)

        for i in range(4):
            ny = y + dy[i]
            nx = x + dx[i]

            if 0<=nx<w and 0<=ny<h:
                if arr[ny][nx] == 0:
                    arr[ny][nx] = arr[y][x] + 1
                    que.append((ny,nx))

    return days

# arr에서 days를 구한다.
def get_days():
    answer = 0
    for row in arr:
        # 안익은 토마토가 있으면 -1
        if 0 in row:
            return -1 
            break
        answer = max(max(row),answer)

    #하루가 더 계산되기 때문에 1을 빼준다
    return (answer -1)

#bfs 탐색 
answer = bfs()

#visited 출력  :
#  1 : 잘익은 토마토
# -1 : 토마토가 없는 칸
#  0 : 안익고 남은 토마토
if DEBUG:
    for i in arr:
        print(*i)

#결과 출력
print(get_days())
