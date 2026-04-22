from collections import deque
def bfs(se):
  y,x=se[0]
  end_y,end_x=se[1]
  dy,dx=[-1,1,0,0],[0,0,-1,1]
  v=[ [[float('inf')]*4 for _ in range(W)] for _ in range(H)]
  q=deque([(y,x,-1,-1)])
  v[y][x]=[0,0,0,0]
  ans=10**8

  while q:
    y,x,d,cnt=q.popleft()
    if y==end_y and x==end_x:
      ans=min(ans,cnt)
      continue

    for i in range(4):
      ny,nx=y+dy[i],x+dx[i]
      if 0<=ny<H and 0<=nx<W and arr[ny][nx]!='*':
        ncnt=cnt if d==i else cnt+1
        if v[ny][nx][i]>ncnt: 
          v[ny][nx][i]=ncnt
          q.append((ny,nx,i,ncnt))

  return ans

W,H=map(int,input().split())
arr=[input() for _ in range(H)]
C_yx=[]

for y in range(H):
  for x in range(W):
    if arr[y][x]=='C': C_yx.append((y,x))
print( bfs(C_yx) )