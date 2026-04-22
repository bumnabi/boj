from collections import deque

def bfs():
  Q=deque()
  Q.append((0,7,0))
  v[0][7][0]=True

  #8방향 탐색:상,하,좌,우,좌상,우상,좌하,우하
  dy,dx=[-1,1,0,0,-1,-1,1,1],[0,0,-1,1,-1,1,-1,1]
  while Q:
    t,y,x=Q.popleft()

    # 시간이 H보다 크거나 도착좌표면 성공 
    # 시간이 H보다 크면 무조건 도착할수 있다.(벽이 모두 사라졌기 때문)
    if t>=H or (y==0 and x==H-1): return 1
    if tbl[t][y][x]=='#': continue

    for i in range(8):
      #next 시간,좌표
      nt,ny,nx=t+1,y+dy[i],x+dx[i]
      #다음 좌표가 유효하고 현재 시간 맵에서 이동가능하면 이동
      if 0<=ny<H and 0<=nx<H and tbl[t][ny][nx]=='.':
        #방문가능하면 방문 등록
        if 0<=nt<H and not v[nt][ny][nx]:
          Q.append((nt,ny,nx))
          v[nt][ny][nx]=True
        elif nt>=H: #시간이 H보다 크면 무조건 성공
          return 1

    #현재 위치 머무르는 경우 추가
    Q.append((t+1,y,x))
  return 0

#input & init global variable
H=8 # 8x8 크기
arr=[input() for _ in range(H)]
tbl=[['........' for _ in range(H)] for _ in range(H)]
v=[[[False]*H for _ in range(H)] for _ in range(H)]

#시간에 따른 지도 변화를 모두 저장해둔다
#원본 복사(0초)
for y in range(H):
  tbl[0][y]=arr[y]

#1초부터 7초까지의 맵 저장
for y in range(1,H):
  for y2 in range(H-1,0,-1):
    tbl[y][y2]=tbl[y-1][y2-1]

#bfs 탐색 및 결과 출력
print(bfs())