from collections import deque

H,W,K=map(int,input().split())
arr=[input() for _ in range(H)]
INF=float('inf')
v=[[K+1]*W for _ in range(H)]

Q=deque()
Q.append((0,0,0,1,1))
v[0][0]=0

dy,dx=[-1,1,0,0],[0,0,-1,1]
ans=INF
while Q:
  y,x,k,d,dn=Q.popleft()
  if y==H-1 and x==W-1:
    ans=min(ans,d)
    continue
  for i in range(4):
    ny,nx=y+dy[i],x+dx[i]
    if not (0<=ny<H and 0<=nx<W): continue
    nv=arr[ny][nx]
    if nv=='0'and v[ny][nx]>k:
      Q.append((ny,nx,k,d+1,1-dn))
      v[ny][nx]=k
    elif nv=='1' and k+1 <= K and v[ny][nx]>k:
      if dn:
        Q.append((ny,nx,k+1,d+1,1-dn))
        v[ny][nx]=k
      else:
        Q.append((y,x,k,d+1,1-dn))
print (ans if ans!=INF else -1)