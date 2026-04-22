import sys
from collections import deque 

# 주어진 좌표에서 dfs 탐색을 하고 같은 섬은 주어진 ID로 변경한다.
# s_dic에 다리 건설 출발 좌표를 저장한다.
def dfs(y,x,ID,s_dic):

    arr[y][x]=ID
    
    for i in range(4):
        ny=y+dy[i]
        nx=x+dx[i]

        if 0<=ny<N and 0<=nx<N:
            if arr[ny][nx]==1:
                dfs(ny,nx,ID,s_dic)
            elif arr[ny][nx]==0 and (ny,nx) not in s_dic:
                s_dic[(ny,nx)]=1

    return 1

# 주어진 좌표로 부터 ID와 다른 섬까지의 모든 다리 경로를 구해본다.
# 가장 작은수를 return 한다.
def bfs(y,x, ID,visited):
    rtn=10**10
    que=deque()

    #출발좌표를 que에 넣는다
    que.append( (y,x,1) )
    visited[y][x]=1
    
    while que:
        y,x,dist=que.popleft()

        for i in range(4):
            ny=dy[i]+y
            nx=dx[i]+x

            # 유효하고, 방문한적이 없으면 
            if 0<=ny<N and 0<=nx<N and not visited[ny][nx]:
                #같은 ID의 섬이라면 continue 
                if arr[ny][nx]==ID: continue
                visited[ny][nx]=1
                #다른섬에 도착한경우라면 
                # (섬은 1000이상의 값,거리값은 최대 100x100이라서 200을 넘을수 없다)
                if arr[ny][nx]>=1000: 
                    rtn=min(rtn, dist) 
                #0이면 바다이고 다리건설을 하는 경우
                if arr[ny][nx]==0:
                    que.append((ny,nx,dist+1))

    return rtn

#input & init 
N=int(input())
arr=[]
for i in range(N):
    arr.append(list(map(int,input().split())))

sys.setrecursionlimit(100000)
dy=[-1,1,0,0]
dx=[0,0,-1,1]

# 섬 갯수를 구하고 각 섬을 고유번호로 채운다. 
# 각 섬은 1000,2000,3000,... 같은 번호로 구분한다
# 예를들면 첫번째 섬은 모두 arr[][]에서 1대신 1000으로 구분된다. 
# 각 섬을 구분해야 출발섬과 도착섬을 구분할 수 있다.
# 그리고 각 섬에서 다리 건설할 출발좌표를 start_dic[]에 저장한다.
island_cnt=0 #섬 개수 정보
start_dic={} #다리 건설할 시작 좌표 모음
for y in range(N):
    for x in range(N):
        if arr[y][x]==1:
            ID=1000*(island_cnt+1)
            start_dic[ID]={} #각 섬에서 다리 건설할 출발 좌표의 모음
            island_cnt+=dfs(y,x, ID,start_dic[ID])

# 섬의 갯수만큼 반복한다. 
# (절반만큼해도 결과는 같다,A-B까지 거리와 B-A까지 거리는 같기 때문이다.)
answer=10**10
for i in range(island_cnt):
    ID=1000*(i+1)
    #각 섬에서의 출발하는 건설거리의 최소값을 저장한다.
    for start_y,start_x in start_dic[ID].keys():
        visited=[[0]*N for _ in range(N)]
        rtn=bfs(start_y,start_x,ID,visited)
        answer=min(rtn,answer)

#결과를 출력한다.
print(answer)