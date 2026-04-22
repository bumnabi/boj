from collections import deque

H,W=map(int,input().split())

arr = [ list(map(int,input().split())) for _ in range(H)]

rh,rw,sy,sx,fy,fx=map(int,input().split())

Q=deque([(sy-1,sx-1,0)])

dy,dx=[-1,1,0,0],[0,0,-1,1]
visited=[[False]*W for _ in range(H)]
visited[sy-1][sx-1]=True 

while Q:
    y,x,cnt=Q.popleft()
    if y==fy-1 and x==fx-1: 
        print(cnt)
        exit()

    for i in range(4):
        ny,nx=dy[i]+y ,dx[i]+x

        if not 0<=ny<H or not 0<=nx<W or visited[ny][nx]: continue
        if i==0: #상
            for nx2 in range(x,min(x+rw,W)):
                if arr[ny][nx2]==1: break
            else:
                visited[ny][nx]=True
                Q.append((ny,nx,cnt+1))
        elif i==1 : #하
            if y+rh>=H: 
                continue
            else:
                for nx2 in range(x,min(x+rw,W)):
                    if arr[y+rh][nx2]==1: break
                else:
                    visited[ny][nx]=True
                    Q.append((ny,nx,cnt+1))
        elif i==2: #좌
            for ny2 in range(y,min(y+rh,H)):
                if arr[ny2][nx]==1: break
            else:
                visited[ny][nx]=True
                Q.append((ny,nx,cnt+1))            
        else: #우
            if x+rw>=W: 
                continue
            else:
                for ny2 in range(y,min(y+rh,H)):
                    if arr[ny2][x+rw]==1: break
                else:
                    visited[ny][nx]=True
                    Q.append((ny,nx,cnt+1))

print(-1)