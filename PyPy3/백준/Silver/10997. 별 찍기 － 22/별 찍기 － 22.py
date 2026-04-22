N=int(input())

if N==1: 
    print('*')
    exit()

#width, hegiht 계산 및 arr 선언
W=1+(N-1)*4
H=7 + 4*(N-2)
arr=[[' ']*W for _ in range(H)]
#이동방향
dy,dx=[0,1,0,-1],[-1,0,1,0]

#방향 및 시작위치 초기화
d=0
y,x=0,W-1
arr[y][x]='*'
#종점이 될때까지 반복
while not (x==W//2 and y==2*N):
    ny,nx=y+dy[d],x+dx[d]

    turn=False
    #next y,x가 유효하면 *
    if 0<=ny<H and 0<=nx<W:
        arr[ny][nx]='*'
        y,x=ny,nx
        
        #방향전환 조건인지 체크(두칸 앞이 * 이면 Turn)
        ny2,nx2=ny+dy[d]*2,nx+dx[d]*2
        if 0<=ny2<H and 0<=nx2<W and arr[ny2][nx2]=='*':
            turn=True 
    #유효한 좌표가 아니면 turn
    else:
        turn=True
    
    #turn 상황이면 방향 idx 변경
    if turn:
        d+=1
        d%=4

#결과 출력
for row in arr:
    print(''.join(row).rstrip())