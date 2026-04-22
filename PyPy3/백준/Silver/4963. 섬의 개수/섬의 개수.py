#4963 섬의 개수 , 실버 2
DEBUG = False  

def dfs(y,x):
    count = 0    
    if DEBUG: print(y,x)
    visited[y][x] = True 
    count += 1 

    for i in range(len(dy)):
        ny = dy[i] + y
        nx = dx[i] + x

        if (0<=ny<h and 0<=nx<w):
            if not visited[ny][nx] and arr[ny][nx]==1:
                count += dfs(ny,nx)
    return count 

# 탐색 방향 정의
#     ↖ ↑   ↗ ← →  ↙ ↓ ↘
dy = [-1,-1,-1, 0,0,1, 1, 1]
dx = [-1,0,  1,-1,1,-1,0, 1]

while True:
    # 값 입력 및 종료조건 체크
    w,h = map(int,input().split())
    if w==0 and h==0: break 

    arr = []
    visited = [ [False]*w for _ in range(h)]
    for i in range(h):
        arr.append(list(map(int,input().split())))

    # 입력된 모든 좌표를 중심으로 dfs 탐색을 한다.
    answer = 0
    for y in range(h):
        for x in range(w):
            # 방문하지 않은 섬이면 탐색
            if not visited[y][x] and arr[y][x] == 1 :
                temp = dfs(y,x)
                if DEBUG: print( (y,x) ,'-->', temp )
                answer += 1 

    print(answer)