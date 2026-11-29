from collections import deque

W,H=map(int,input().split())
arr=[list(map(int,input().split())) for _ in range(H)]
visited=[[False]*W for _ in range(H)]

Q=deque()

for y in range(H):
    for x in range(W):
        if arr[y][x]==1:
            Q.append((y,x,0))
            visited[y][x]=1
dirs=[(-1,0),(1,0),(0,-1),(0,1)]

while Q:
    y,x,day=Q.popleft()
    # print(y,x,day)
    for dy,dx in dirs:
        ny=y+dy
        nx=x+dx
        if 0<=ny<H and 0<=nx<W and not visited[ny][nx] and arr[ny][nx]==0:
            visited[ny][nx]=True
            arr[ny][nx]=1
            Q.append((ny,nx,day+1))

#안익은 토마토(0)을 카운트
cnt_zero=0
for row in arr:
    cnt_zero+=row.count(0)

#안익은 토마토가 있으면 -1 출력
#모두 익었으면 day출력
if cnt_zero:
    print(-1)
else:
    print(day)