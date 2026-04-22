from collections import deque

def ice_melt(Q):
  for _ in range(len(Q)):
    y,x=Q.popleft()
    A[y][x]='.'
    for i in range(4):
      ny,nx=y+dy[i],x+dx[i]
      if 0<=ny<H and 0<=nx<W and A[ny][nx]=='X':
        Q.append((ny,nx))
        A[ny][nx]='.'

def swan_move(Q,NQ):
  while Q:
    y,x=Q.popleft()
    if (y,x)==swan_yx[1]:
      return True

    for i in range(4):
      ny,nx=y+dy[i],x+dx[i]
      if 0<=ny<H and 0<=nx<W and not v_swan[ny][nx]:
        v_swan[ny][nx]=True
        if A[ny][nx] in '.L': Q.append((ny,nx))
        elif A[ny][nx] == 'X': NQ.append((ny,nx))

  return False

H,W=map(int,input().split())
A=[list(input()) for _ in range(H)]

dy,dx=[-1,1,0,0],[0,0,-1,1]
v_swan=[[False]*W for _ in range(H)]
swan_yx=[]

Q_ice=deque()
Q_swan_c,Q_swan_n=deque(),deque()
for y in range(H):
  for x in range(W):
    if A[y][x]=='L':
      swan_yx.append((y,x))
    if A[y][x] in '.L':
      Q_ice.append((y,x))

Q_swan_c.append(swan_yx[0])
ans=0
while not swan_move(Q_swan_c,Q_swan_n):
  ice_melt(Q_ice)
  Q_swan_c,Q_swan_n=Q_swan_n,deque()
  ans+=1

print(ans)