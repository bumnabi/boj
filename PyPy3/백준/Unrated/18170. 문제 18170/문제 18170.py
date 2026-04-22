from collections import deque

def find_coin():
  rtn=[]
  i=0
  for y in range(H):
    for x in range(W):
      if tbl[y][x]=='o':
        rtn.append(y)
        rtn.append(x)
  return rtn

def isnok(y,x):
  return not (0<=y<H and 0<=x<W)

def isok(y,x):
  return (0<=y<H and 0<=x<W)

def move(y,x,ny,nx):
  #next 좌표로 이동하는 경우 
  # #이 아니어서 이동 또는 밑으로 떨어지는 경우
  if isok(ny,nx) and tbl[ny][nx]=='#': 
    return (y,x)
  else: #ny,nx 좌표로 이동하지 못하는 경우 
    return (ny,nx)

def bfs(y1,x1,y2,x2):
  global ans
  Q=deque()
  Q.append((y1,x1,y2,x2,0))
  visited={}
  while Q:
    y1,x1,y2,x2,cnt=Q.popleft()

    for dy,dx in zip([-1,1,0,0],[0,0,-1,1]):
      ny1,nx1=y1+dy,x1+dx
      ny2,nx2=y2+dy,x2+dx

      ny1,nx1=move(y1,x1,ny1,nx1)
      ny2,nx2=move(y2,x2,ny2,nx2)

      if isnok(ny1,nx1) and isnok(ny2,nx2):
        continue
      elif isnok(ny1,nx1) or isnok(ny2,nx2):
        ans=min(ans,cnt+1)
        return
      if (ny1,nx1,ny2,nx2) not in visited:
        visited[(ny1,nx1,ny2,nx2)]=True
        Q.append((ny1,nx1,ny2,nx2,cnt+1))

H,W=map(int,input().split())
tbl=[list(input()) for _ in range(H)]
y1,x1,y2,x2=find_coin()

ans=10**9
bfs(y1,x1,y2,x2)
print(ans if ans!=10**9 else -1)