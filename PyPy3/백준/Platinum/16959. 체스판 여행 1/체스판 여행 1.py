from collections import *

knight=((-2,1),(-2,-1),(2,1),(2,-1),(-1,-2),(1,-2),(-1,2),(1,2))
bishop=((-1,-1),(-1,1),(1,-1),(1,1))
rook=((-1,0),(1,0),(0,-1),(0,1))
move=(bishop,rook,knight)

def start():
  for i in range(N):
    for j in range(N):
      if board[i][j]==1:
        return i,j

def BFS():
  v = [[[[[0]*N*N for i in range(N)] for i in range(N)] for i in range(3)] for i in range(8)]
  dq = deque([(p,*S,1,0,-1) for p in range(3)])
  while dq:
    p,y,x,n,cnt,d = dq.popleft()
    if v[d][p][y][x][n]: continue
    v[d][p][y][x][n] = 1
    if board[y][x]==n+1:
      if n==N**2-1:
        return cnt
      dq.appendleft((p,y,x,n+1,cnt,-1))
      continue
    for i in [1,2]:
      dq.append(((p+i)%3,y,x,n,cnt+1,-1))
    
    for i,(dy,dx) in enumerate(move[p]):
        ny,nx = y+dy,x+dx

        if 0<=ny<N and 0<=nx<N:
            if p!=2 and i==d:
                dq.appendleft((p,ny,nx,n,cnt,i))
            else:
                dq.append((p,ny,nx,n,cnt+1,i))

N = int(input())
board = [[*map(int,input().split())] for i in range(N)]
S = start()
print(BFS())