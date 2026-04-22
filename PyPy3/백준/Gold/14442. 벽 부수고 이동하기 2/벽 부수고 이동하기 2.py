from collections import deque

def bfs():
  Q=deque()
  Q.append((0,0,0,1))
  v[0][0]=0

  dy,dx=[-1,1,0,0],[0,0,-1,1]
  rtn=INF
  while Q:
    y,x,k,d=Q.popleft() #좌표,벽부순 횟수,distance 거리
    if y==H-1 and x==W-1:
      rtn=min(rtn,d)
      continue
    #벽 부순 횟수를 visited[][]에 저장
    #벽을 부순 횟수가 더 작으면 재방문 허용
    for i in range(4):
      ny,nx,nk=y+dy[i],x+dx[i],k+1
      #유효한 좌표일때
      if 0<=ny<H and 0<=nx<W: 
        #길이고 벽부순 횟수가 적으면 Q추가
        if arr[ny][nx]=='0'and v[ny][nx]>k:
          Q.append((ny,nx,k,d+1))
          v[ny][nx]=k
        #벽이고,한번더 벽을 부술 수 있고, 벽부순 횟수가 기존방문 보다 적으면 Q추가
        elif arr[ny][nx]=='1' and K>=nk and v[ny][nx]>nk:
          Q.append((ny,nx,nk,d+1))
          v[ny][nx]=nk
  return (rtn if rtn!=INF else -1)

#입력 & visited[][]에는 K+1로 초기화
H,W,K=map(int,input().split())
arr=[input() for _ in range(H)]
INF=float('inf')
v=[[K+1]*W for _ in range(H)]

print(bfs())