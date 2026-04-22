from collections import deque

def bfs(y,x,k):
  Q=deque()
  Q.append((y,x))
  v[y][x]=k
  l=[(y,x)]
  cnt=1

  while Q:
    y,x=Q.popleft()
    for i in range(4):
      ny,nx=y+dy[i],x+dx[i]
      if 0<=ny<H and 0<=nx<W and arr[ny][nx]=='0' and not v[ny][nx] :
        v[ny][nx]=k
        cnt+=1
        Q.append((ny,nx))
        l.append((ny,nx))

  area_cnt[k]=cnt


H,W=map(int,input().split())
arr=[input() for _ in range(H)]
v=[[0]*W for _ in range(H)]
dy,dx=[-1,1,0,0],[0,0,-1,1]
area_cnt={}

k=1
for y in range(H):
  for x in range(W):
    if not v[y][x] and arr[y][x]=='0':
      bfs(y,x,k)
      k+=1

for y in range(H):
  for x in range(W):
    cnt=0
    if v[y][x]==0:
      cnt=1
      area_list=[]
      for i in range(4):
        ny,nx=y+dy[i],x+dx[i]
        if 0<=ny<H and 0<=nx<W and v[ny][nx]:
          if v[ny][nx] not in area_list:
            cnt+=area_cnt[v[ny][nx]]
            area_list.append(v[ny][nx])
    print(cnt%10,end='')
  print()