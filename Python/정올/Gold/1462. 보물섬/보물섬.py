from collections import deque

def bfs(y,x):
    Q=deque([(y,x,0)])
    visited[y][x]=True

    dy=[-1,1,0,0]
    dx=[0,0,-1,1]

    while Q:
        y,x,h=Q.popleft()
        for i in range(4):
            ny,nx=y+dy[i], x+dx[i]

            if 0<=ny<H and 0<=nx<W and not visited[ny][nx] and arr[ny][nx]=='L':
                visited[ny][nx]=True
                Q.append((ny,nx,h+1))

    return h

H,W=map(int,input().split())
arr=[list(input()) for _ in range(H)]

ans=0
for y in range(H):
    for x in range(W):
        if arr[y][x]=='L':
            visited=[[False]*W for _ in range(H)]
            ans=max(ans,bfs(y,x))

print(ans)

