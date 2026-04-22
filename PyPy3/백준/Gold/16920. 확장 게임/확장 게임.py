from collections import deque

def bfs():
  dy,dx=(-1,1,0,0),(0,0,-1,1)

  #유효한 데이타가 있는 동안 반복
  is_valid=True
  while is_valid:
    is_valid=False

    #player별로 순차적으로 deque()을 처리한다. 
    for p in range(1,P+1):
      # 각 player별로 이동회수 S[] 만큼을 반복
      for _ in range(S[p]):
        # deque() 길이만큼을 pop 하고 반복
        for _ in range(len(castle[p])):
          y,x=castle[p].popleft()
          # 상하좌우로 이동하고 업데이트 
          for i in range(4):
            ny,nx=y+dy[i],x+dx[i]
            #유효한 좌표이고 방문한적 없으면 
            if 0<=ny<H and 0<=nx<W and v[ny][nx]==-1 and arr[ny][nx] == '.':
              castle[p].append((ny,nx))
                
              v[ny][nx]=p
              ans[p]+=1
        if not castle[p]: break
      #caltle[p]에 처리할 데이타가 있으면 is_valid=True 처리 (while문을 더 반복해야 함)
      if castle[p]: is_valid=True

#입력처리
H,W,P=map(int,input().split())
S=[0]+list(map(int,input().split()))
arr=[input() for _ in range(H)]

#player별로 별도 deque()을 두어야 한다.
castle=[deque() for _ in range(P+1)]
v=[[-1]*W for i in range(H)]
ans=[0]*(P+1)
for y in range(H):
  for x in range(W):
    if '0'<= arr[y][x] <='9':
      p=int(arr[y][x])
      #player별로 deque에 좌표 추가 및 visited 처리 ans 업데이트
      castle[p].append((y,x))
      v[y][x]=p
      ans[p]+=1

#bfs 탐색 및 정답출력
bfs()
print(*ans[1:])