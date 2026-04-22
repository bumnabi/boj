#주요알고리즘
#visited에 미방문(0),방문(1),탈출(2) 로 업데이트 하여 탐색 회수를 줄이며 해결가능하다. 

#dfs로 방향을 따라가다가 탈출경로를 만나면, 해당 경로들은 모두 탈출경로인 2로 v[][]업데이트
#방향을 따라가다가 이미 방문한 미탈출경로 1을 만나면 그만 탐색

import sys 
sys.setrecursionlimit(200000)

def dfs(y,x,depth):
    global ans 
    P=arr[y][x]
    cnt=0
    #arr[y][x] Path에 따른 next 좌표 계산
    dic={'U':(y-1,x),'R':[y,x+1],'D':[y+1,x],'L':[y,x-1]}

    ny,nx=dic[P]
    outside=False
    #유효한 좌표이면
    if 0<=ny<H and 0<=nx<W:
        #미방문이면 dfs 탐색
        if v[ny][nx]==0:
            v[ny][nx]=1
            if dfs(ny,nx,depth+1):
                v[y][x]=2
                return True
        #탈출경로로 이어지면 탈출 처리
        elif v[ny][nx]==2:
            outside=True
    else: #경계선을 벗어나는 경우면 탈출처리
        outside=True
    #탈출처리 
    if outside:
        v[y][x]=2   #2로 설정
        ans+=depth  #answer update
        return True  
    
    return False

H,W=map(int,input().split())
arr=[input() for _ in range(H)]
#0 미방문 1 방문 2 탈출경로
v=[[0]*W for _ in range(H)]

ans =0

#각 좌표가 미방문이면 방문
for y  in range(H):
    for x in range(W):
        if v[y][x]==0: 
            v[y][x]=1
            #dfs return값이 true이면 탈출성공 : v[][]=2로 탈출경로로 표시
            if dfs(y,x,1):
                v[y][x]=2

print(ans)