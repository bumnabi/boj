from collections import deque 

H,W=map(int,input().split())
sy,sx,ey,ex = map(int,input().split())
arr=[list(input()) for _ in range(H)]

def bfs(sy,sx,ey,ex):
    Q=deque([(sy,sx,0)])
    V=[[False]*W for _ in range(H)]
    V[sy][sx]=True

    dy,dx=[-1,1,0,0],[0,0,-1,1]
    while Q:
        y,x,cnt=Q.popleft()
        if (y,x)==(ey,ex): return cnt+1

        for i in range(4):
            ny,nx=y+dy[i],x+dx[i]
            if 0<=ny<H and 0<=nx<W and not V[ny][nx]:
                V[ny][nx]=True
                if arr[ny][nx]=='1':
                    Q.append((ny,nx,cnt+1))
                else:
                    Q.appendleft((ny,nx,cnt))
    return -1

print(bfs(sy-1,sx-1,ey-1,ex-1))