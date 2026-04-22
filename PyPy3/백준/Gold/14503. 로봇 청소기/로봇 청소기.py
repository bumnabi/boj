from collections import deque

def bfs(y,x,d):
  #동서남북 d초기값을 반시계 방향 인덱스로 변환
  d_chg={0:0,1:3,2:2,3:1} #0:북->0(상), 1:동->3(우), 2:남->2(하),3:서->1(좌)
  d=d_chg[d]

  Q=deque()
  Q.append((y,x,d))
  v[(y,x)]=True
  ans=1
  
  dy,dx=[-1,0,1,0],[0,-1,0,1]
  while Q:
    y,x,d=Q.popleft()
    #4방향 탐색: 반시계 방향 90' 상 좌 하 우
    for i in range(4):
      ni=(d+1+i)%4
      ny,nx=y+dy[ni],x+dx[ni]
      #유효한 좌표이고, 청소하지 않은 방이면
      if 0<=ny<H and 0<=nx<W and arr[ny][nx]==0 and (ny,nx) not in v:
        Q.append((ny,nx,ni))
        v[(ny,nx)]=True
        ans+=1
        break #청소기 이동하면 그만 탐색
    else: #모두 청소가 되었으면 후진
      ny,nx=y-dy[d],x-dx[d]
      #유효한 좌표이면
      if 0<=ny<H and 0<=nx<W and arr[ny][nx]==0:
        Q.append((ny,nx,d))
      else: #유효한 좌표가 아니면 while 중단
        break
  return ans

#입력
H,W=map(int,input().split())
y,x,d=map(int,input().split())
arr=[list(map(int,input().split())) for _ in range(H)]

v={}
#bfs 탐색
print(bfs(y,x,d))