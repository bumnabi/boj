from collections import deque

def mii():
    return map(int,input().split())

#bfs 탐색 :visited[][]에는 출발점으로 부터의 이동칸수를 저장한다
def bfs(y,x):
    Q=deque()
    Q.append([y,x,0])
    dy,dx=[-1,1,0,0],[0,0,-1,1]

    visited[y][x]=0
    while Q:
        y,x,l=Q.popleft()
        for i in range(4):
            ny,nx=y+dy[i],x+dx[i]
            if 0<=ny<H and 0<=nx<W:
              if visited[ny][nx]==-1 and arr[ny][nx]!=-1:
                visited[ny][nx]=l+1
                Q.append([ny,nx,l+1])

#이동 칸 수별 루피의 수입을 계산한다.
def calc_cost():
    for y in range(H):
      for x in range(W):
          if visited[y][x] != -1:
              key = visited[y][x]
              if key in cost:
                cost[key] += arr[y][x]
              else:
                cost[key] = arr[y][x]

# 최대 수입을 계산한다.
def max_cost():
    ans=0
    total=0
    for i in sorted(cost.keys()):
        total+=cost[i]
        ans=max(ans,total-C*i)

    print(ans)

if __name__=='__main__':
  # input & init vars
  H,W,C=mii()
  start_y,start_x=mii()
  arr=[list(mii()) for _ in range(H)]
  visited=[ [-1]*W for _ in range(H) ]
  cost={}

  # bfs and update length info to visited
  bfs(start_y-1,start_x-1)

  calc_cost()
  max_cost()