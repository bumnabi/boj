
def move2(p,MAX,s):
  r=s%((MAX-1)*2)
  rtn=[0]
  if p>=r:
    p-=r
  elif p+(MAX-1)>=r:
    p=r-p
    rtn[0]=1
  else:
    p=MAX-1 - (r-p-(MAX-1))
  rtn.append(p)
  return rtn

#주어진 좌표의 물고기가 next[][]로 이동
#상하 좌우 다른방향으로 움직여도 움직이는 방식은 하나로 볼수 있다.
#up,left 는 완전 동일, down,right 방향은 결과를 대칭시키면 된다.
def move(y,x,fish,next):
  s,d,z=fish
  if d==1: #up
    d2,y=move2(y,H,s)
    if d2==1: d=2
  elif d==2: #down 
    d2,y=move2(H-1-y,H,s)
    if d2==1: d=1
    y=H-1-y
  elif d==3:#right
    d2,x=move2(W-1-x,W,s)
    if d2==1: d=4
    x=W-1-x
  elif d==4: #left
    d2,x=move2(x,W,s)
    if d2==1: d=3

  if next[y][x]:
    if next[y][x][2] < z:
      next[y][x]=(s,d,z)
  else:
    next[y][x]=(s,d,z)

#입력 및 변수 처리
H,W,M=map(int,input().split())
arr1=[[()]*W for _ in range(H)]
arr2=[[()]*W for _ in range(H)]
for i in range(M):
  y,x,s,d,z=map(int,input().split())
  arr1[y-1][x-1]=(s,d,z)

#물고기 이동 및 낚시
ans=0
cur,next=arr1,arr2

#낚시꾼이 가로 방향으로 모두 지나가는 동안 반복
for i in range(W):
  getfish=False
  #각 좌표의 물고기들 이동
  for y in range(H):
    for x in range(W):
      if cur[y][x]: # 물고기가 있으면
        # 아직 낚시를 하지 않았으면 낚시
        # (낚시꾼의 위치와 현재x좌표가 일치할 때만 낚시가 가능)
        if i==x and not getfish: 
          ans+=cur[y][x][2]
          getfish=True
        else: # 물고기 이동
          move(y,x,cur[y][x],next)
  #cur,next swap
  cur,next=next,cur
  next=[[()]*W for _ in range(H)]
#정답 출력
print(ans)