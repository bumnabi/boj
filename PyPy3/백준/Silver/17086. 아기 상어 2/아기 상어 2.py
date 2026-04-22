from collections import deque
def bfs(y,x):
    v=[[0]*W for _ in range(H)]
    q=deque([(y,x,0)])
    v[y][x]=1

    dy,dx=[-1,1,0,0,-1,-1,1,1],[0,0,-1,1,-1,1,1,-1]
    while q:
        y,x,dist=q.popleft()

        if arr[y][x]:
            return dist

        for i in range(8):
            ny,nx=y+dy[i],x+dx[i]
            if 0<=ny<H and 0<=nx<W and v[ny][nx]==0:
                v[ny][nx]=1
                q.append((ny,nx,dist+1))
    
    return 0

H,W = map(int,input().split())
arr = [list(map(int,input().split())) for _ in range(H)]
ans=0
for y in range(H):
    for x in range(W):
        if arr[y][x]==0:
            rtn=bfs(y,x)
            ans=max(rtn,ans)
print(ans)