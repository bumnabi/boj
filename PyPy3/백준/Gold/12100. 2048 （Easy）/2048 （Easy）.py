from itertools import product
import copy

def mov2(R1,R2,arr,dir):
    #up,left,right,down
    dy,dx=[-1,0,0,1],[0,-1,1,0]

    #주어진 Range R1,R2 방향에 따라서 
    #y,x 데이타가 0이 아니면 dir 방향으로 
    # 다음 위치값이 0이면 값을 옮기고
    # 다음 위치값이 같은 값이면 합한다
    # 0이 아닌값이 있다면 멈춘다
    for y in R1:
        for x in R2:
            if arr[y][x]!=0:
                value=arr[y][x]
                ny,nx=y,x
                py,px=y,x
                while True:
                    ny=ny+dy[dir]
                    nx=nx+dx[dir]
                    if 0<=ny<N and 0<=nx<N:
                        if arr[ny][nx]==0:
                            arr[ny][nx]=value
                            arr[py][px]=0
                            py,px=ny,nx
                        elif arr[ny][nx]==value:
                            arr[ny][nx]=value*2+10000
                            arr[py][px]=0
                            py,px=ny,nx
                            break
                        else:
                            break                            
                    else:
                        break

    for y in range(N):
        for x in range(N):
            if arr[y][x] >= 10000:
                arr[y][x] -= 10000

def move(dir,arr):
    #방향에 따라서 데이타를 옮기고 합할 range()가 달라진다
    if dir==0:   #up
        mov2(range(N),range(N),arr,dir)

    elif dir==1: #left
        mov2(range(N),range(N),arr,dir)

    elif dir==2: #right
        mov2(range(N),range(N-1,-1,-1),arr,dir)

    else: #down
        mov2(range(N-1,-1,-1),range(N),arr,dir)
    
def arr_max(arr):
    rtn=0
    for y in range(N):
        rtn=max(max(arr[y]),rtn)

    return rtn

#입력
N=int(input())
arr_original=[list(map(int,input().split())) for _ in range(N)]

ans=0
#5번 움직일수 있는 모든 조합을 구하고 최대값을 구한다.
for dir in product([0,1,2,3],repeat=5):
    arr_copy=copy.deepcopy(arr_original)
    for i in dir:
        move(i,arr_copy)
    ans=max(ans,arr_max(arr_copy))

print(ans)