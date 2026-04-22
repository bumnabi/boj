#공기 순환 실행
def air_roate(tbl,dy,dx,acleaner,y_low,y_high):
  y1,x1 = acleaner[0],acleaner[1]
  idx=0
  while True:
    ny1,nx1 = y1+dy[idx],x1+dx[idx]
    if ny1==acleaner[0] and nx1==acleaner[1]: 
      tbl[y1][x1]=0
      break 

    if y_low<=ny1<=y_high and 0<=nx1<W:
      if tbl[y1][x1]!=-1:
        tbl[y1][x1]=tbl[ny1][nx1]
      y1,x1=ny1,nx1
    else:
      idx+=1

#bfs 탐색 알고리즘을 기반으로 먼지 확산 및 공기순환한다
def bfs( ):
  #먼지확산 방향
  dy,dx = [-1,1,0,0],[0,0,-1,1]
  #공기순환 방향1,2 (그림과는 반대로 순환하며 먼지를 이동시킨다.)
  ac1_dy,ac1_dx=[-1,0,1,0],[0,1,0,-1]
  ac2_dy,ac2_dx=[1,0,-1,0],[0,1,0,-1]

  sec=0
  cur,next = arr1,arr2
  # T초동안 반복 
  while sec <= T:
    #current 배열을 next로 복사
    for y in range(H):
      for x in range(W):
        next[y][x]=cur[y][x]

    #모든 좌표에서 먼지 확산 
    for y in range(H):
      for x in range(W):
        if cur[y][x]<=0: continue
        # 4방향으로 확산하여 next에 반영
        for i in range(4):
          ny,nx = dy[i]+y,dx[i]+x
          if 0<=ny<H and 0<=nx<W and cur[ny][nx]!=-1:
            dust=cur[y][x]//5
            next[ny][nx] += dust
            next[y][x] -= dust
    #공기 순환
    air_roate(next,ac1_dy,ac1_dx,air_cleaner[0],0,air_cleaner[0][0])
    air_roate(next,ac2_dy,ac2_dx,air_cleaner[1],air_cleaner[1][0],H-1)
    #시간 증가 & next 및 current swap
    sec +=1
    next,cur = cur,next

  ans=0
  for y in range(H):
    ans+=sum(next[y])
  return ans + 2 # 공기청정기 -2 보정

# input & global variables
H,W,T=map(int,input().split())
arr1=[list(map(int,input().split())) for _ in range(H) ]
arr2=[[0]*W for _ in range(H)]

# air cleaner 위치 식별 및 저장
air_cleaner=[]
for y in range(H):
  for x in range(W):
    if arr1[y][x]==-1:
      air_cleaner.append((y,x))

#bfs 호출 및 결과 출력
print(bfs())