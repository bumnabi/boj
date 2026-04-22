from collections import deque

def bfs():
  Q=deque()
  Q.append((1,1))
  v[1][1]=L_ON_VISIT
  ans=1

  dy,dx=[-1,1,0,0],[0,0,-1,1]
  while Q:
    y,x=Q.popleft()
    #(y,x) 방에 스위치가 있으면
    if (y,x) in room_sw:
      #불이 꺼져있는 방들 스위치를 켠다
      for ny,nx in room_sw[(y,x)]:
        if v[ny][nx]<=L_OFF_YES_SWITCH:
          ans+=1
          # (ny,nx)방이 방문가능한 방이라면 Q에 추가,(ny,nx)는 이미 지나온 경로중에 있었던 방이다
          if (ny,nx) in visit_later:
            Q.append((ny,nx))
            v[ny][nx]=L_ON_VISIT
            del visit_later[(ny,nx)]
          else:
            v[ny][nx]=L_ON_NOT_VISIT
    #현재 방 상하좌우 방 중에 방문가능한 방으로 방문
    for i in range(4):
      ny,nx=y+dy[i],x+dx[i]
      if 0<=ny<=N and 0<=nx<=N:
        # 스위치가 존재하지만 아직 불이 켜지지 않은 방은 나중에 방문할 방으로 추가
        if v[ny][nx]==L_OFF_YES_SWITCH: 
          visit_later[(ny,nx)]=True
        # 불이 켜져있고 방문하지 않은 방이면 방문
        elif v[ny][nx]==L_ON_NOT_VISIT:
          Q.append((ny,nx))
          v[ny][nx]=L_ON_VISIT
  return ans

# 입력
N, M = map(int, input().split())

#방문정보 저장
L_OFF_NO_SWITCH=0   # 불이 꺼져있고, 켜는 스위치가 없는 방
L_OFF_YES_SWITCH=1  # 불이 꺼져있고, 켜는 스위치가 있는 방
L_ON_NOT_VISIT=2    # 불이 켜져있고, 아직 방문하지 않은 방
L_ON_VISIT=3        # 이미 방문한 방
v=[[0]*(N+1) for _ in range(N+1)] 

room_sw={}          # 방이 가지고 있는 스위치 정보를 저장
visit_later={}      # 불이 꺼져있지만 나중에 방문할 방 저장

#입력 처리 : 방 스위치 정보를 저정한다
for _ in range(M):
  x1,y1,x2,y2=map(int,input().split())
  v[y2][x2]=L_OFF_YES_SWITCH
  if (y1,x1) not in room_sw:
      room_sw[(y1,x1)]=[(y2,x2)]
  else:
      room_sw[(y1,x1)].append((y2,x2))

print(bfs())