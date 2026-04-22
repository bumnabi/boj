from collections import deque

def bfs():
    Q=deque()
    Q.append((0,0,0,1))
    v[0][0]=0

    dy,dx=[-1,1,0,0],[0,0,-1,1]
    rtn=INF
    while Q:
        y,x,k,d=Q.popleft()
        # print((y,x),k,d)
        if y==H-1 and x==W-1:
            rtn=min(rtn,d)
            continue
        for i in range(4):
            ny,nx=y+dy[i],x+dx[i]
            if 0<=ny<H and 0<=nx<W:
                nk=k+int(arr[ny][nx])
                if nk<2 and v[ny][nx]>nk:
                    v[ny][nx]=nk
                    Q.append((ny,nx,nk,d+1))

    return (rtn if rtn!=INF else -1)

H,W=map(int,input().split())
K=1
arr=[input() for _ in range(H)]
INF=float('inf')
v=[[INF]*W for _ in range(H)]

print(bfs())