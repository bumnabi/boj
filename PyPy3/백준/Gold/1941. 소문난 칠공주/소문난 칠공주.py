from itertools import combinations as comb
def bfs(tbl,y,x):
  v[y][x]=True
  dy,dx=(-1,1,0,0),(0,0,-1,1)
  rtn=1
  for i in range(4):
    ny,nx=dy[i]+y, dx[i]+x
    if 0<=ny<5 and 0<=nx<5 and tbl[ny][nx] and not v[ny][nx]:
      rtn+=bfs(tbl,ny,nx)
  return rtn

ans=0
l=[list(input()) for _ in range(5)]
yx=[(y,x) for y in range(5) for x in range(5)]
for club in comb(yx,7):
  v=[ [False]*5 for i in range(5)]
  tbl=[[0]*5 for _ in range(5)]
  for y,x in club: tbl[y][x]=True
  if bfs(tbl,club[0][0],club[0][1])==7:
    s=''
    for y,x in club:
      s+=l[y][x]
    if s.count('S')>s.count('Y'): ans+=1
print(ans)