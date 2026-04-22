from collections import deque 

def bfs(y,x,dir):
    v=[[[False]*4 for _ in range(W)] for i in range(H)]
    q=deque([(y,x,dir,0)])
    v[y][x][dir]=True

    #U, R, D, L
    dy,dx=[-1,0,1,0],[0,1,0,-1]
    reflector1={0:1,1:0,2:3,3:2} # / 반사판
    reflector2={0:3,1:2,2:1,3:0} # \ 반사판
    while q:
        y,x,dir,dist=q.popleft()

        ny,nx=y+dy[dir],x+dx[dir]
        if 0<=ny<H and 0<=nx<W:
            if arr[ny][nx]=='C': return dist+1
            if arr[ny][nx]=='/': dir=reflector1[dir]
            if arr[ny][nx]=='\\': dir=reflector2[dir]
            if v[ny][nx][dir]:
                return INF
            else:
                q.append((ny,nx,dir,dist+1))
                
        else:
            return dist+1

H,W=map(int,input().split())
arr=[input() for _ in range(H)]
Y,X=map(int,input().split())
INF=float('inf')

ans=(-1,-1)
dic='URDL'
for i in range(4):
    rtn=bfs(Y-1,X-1,i)
    if ans[0]<rtn:
        ans=(rtn,dic[i])

print(ans[1])
print('Voyager' if ans[0]==INF else ans[0])