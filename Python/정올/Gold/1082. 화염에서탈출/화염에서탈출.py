from collections import deque 
# 불이 확산되는 정보를 v에 업데이트 한다
def bfs_fire(Q,v):
    while Q:
        y,x,d=Q.popleft()
        for i in range(4):
            ny,nx=y+dy[i],x+dx[i]

            if 0<=ny<H and 0<=nx<W and arr[ny][nx] not in "XD" and v[ny][nx]==-1:
                v[ny][nx]=d+1
                Q.append((ny,nx,d+1))

# J의 탈출여부를 탐색 : J는 벽이 아니고 불이 확산되지 않은 공간만 이동할 수 있다.
def bfs_j(yx,v):
    Q.append(yx)
    while Q:
        y,x,d=Q.popleft()
        nd=d+1
        if arr[y][x]=='D':
            print(d)
            return
        for i in range(4):
            ny,nx=y+dy[i],x+dx[i]

            #방문가능한 좌표이면
            if 0<=ny<H and 0<=nx<W and v[ny][nx]==-1 and arr[ny][nx]!='X':
                #집이거나 불이 아직 오지 않은곳이면 방문
                if arr[ny][nx]=='D' or ( nd<v_fire[ny][nx] or v_fire[ny][nx]==-1):
                    v[ny][nx]=nd
                    Q.append((ny,nx,d+1))
            
    print('impossible')

#입력 및 초기화
H,W=map(int,input().split())
arr=[input() for _ in range(H)]
v_fire=[[-1]*W for _ in range(H)]
v_man=[[-1]*W for _ in range(H)]
dy,dx=[-1,1,0,0],[0,0,-1,1]

# 용사와 불의 위치 파악 
man_yx=()
Q=deque()
for y in range(H):
    for x in range(W):
        if arr[y][x]=='S':  #용사 시작점
            man_yx=(y,x,0)
            v_man[y][x]=0
        if arr[y][x]=='*':  #불 시작점
            Q.append((y,x,0))
            v_fire[y][x]=0

# 불확산 경로 확인
bfs_fire(Q,v_fire)

# print(*v_fire,sep='\n')

# 탈출 경로 확인
bfs_j(man_yx,v_man)