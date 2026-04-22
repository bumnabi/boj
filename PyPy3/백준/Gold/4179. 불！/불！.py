from collections import deque 

def bfs_fire(Q,v):
    while Q:
        y,x=Q.popleft()
        for i in range(4):
            ny,nx=y+dy[i],x+dx[i]

            if 0<=ny<H and 0<=nx<W and arr[ny][nx]!='#' and v[ny][nx]==-1:
                v[ny][nx]=v[y][x]+1
                Q.append((ny,nx))

def bfs_j(yx,v):
    Q.append(yx)
    while Q:
        y,x,d=Q.popleft()
        for i in range(4):
            ny,nx=y+dy[i],x+dx[i]

            if 0<=ny<H and 0<=nx<W:
                if arr[ny][nx]!='#' and v[ny][nx]==-1 and ((d+1)<v_fire[ny][nx] or v_fire[ny][nx]==-1):
                    v[ny][nx]=d+1
                    Q.append((ny,nx,d+1))
            else:
                print(d+1)
                return
            
    print('IMPOSSIBLE')

H,W=map(int,input().split())
arr=[input() for _ in range(H)]
v_fire=[[-1]*W for _ in range(H)]
v_j=[[-1]*W for _ in range(H)]
dy,dx=[-1,1,0,0],[0,0,-1,1]

j_yx=()
Q=deque()
for y in range(H):
    for x in range(W):
        if arr[y][x]=='J': 
            j_yx=(y,x,0)
            v_j[y][x]=0
        if arr[y][x]=='F': 
            Q.append((y,x))
            v_fire[y][x]=0

bfs_fire(Q,v_fire)
bfs_j(j_yx,v_j)