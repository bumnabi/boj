def sol(k):
    dy=[-1,0,1,0]
    dx=[0,1,0,-1]
    visited=[[False]*W for _ in range(H)]

    y,x=H-1,0
    visited[y][x]=True
    k-=1
    dir=0

    while k>0:
        ny=y+dy[dir]
        nx=x+dx[dir]

        if 0<=ny<H and 0<=nx<W and not visited[ny][nx]:
            visited[ny][nx]=True
            k-=1
            y,x=ny,nx
        else:
            dir+=1 
            dir%=4
    
    print(x+1,H-y)

W,H=map(int,input().split())
K=int(input())

if K > (W*H):
    print(0)
else:
    sol(K)
