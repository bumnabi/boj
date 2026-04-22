from collections import deque

def bfs(y,x):
    visited=[[False]*W for i in range(H)]
    dy,dx=[-1,1,0,0],[0,0,-1,1]
    Q=deque()
    Q.append((y,x,0))
    visited[y][x]=True

    while Q:
        y,x,d=Q.popleft()

        for i in range(4):
            ny,nx = y+dy[i],x+dx[i]
            if 0<=ny<H and 0<=nx<W and arr[ny][nx]=='L' and not visited[ny][nx]:
                visited[ny][nx]=True
                Q.append((ny,nx,d+1))
    return d

H,W=map(int,input().split())
arr=[input() for _ in range(H)]

ans=0
for y in range(H):
    for x in range(W):
        if arr[y][x]=='L':
            ans=max(ans,bfs(y,x))
print(ans)