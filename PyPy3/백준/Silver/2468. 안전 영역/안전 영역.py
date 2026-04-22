import sys 
sys.setrecursionlimit(10000)

dy=[-1,1,0,0]
dx=[0,0,-1,1]
#dfs 탐색 수행
def dfs(y,x,level):
    for i in range(4):
        ny=dy[i]+y 
        nx=dx[i]+x

        if 0<=ny<N and 0<=nx<N:
            if arr[ny][nx] > level and not visited[ny][nx]:
                visited[ny][nx]=True
                dfs(ny,nx,level)
    
    return 1

#입력 및 초기화 
N=int(input())
arr=[]

max_level=0
for _ in range(N):
    arr.append(list(map(int,input().split())))
    max_level=max(max_level,max(arr[-1]))

answer=0
#모든 수위(level)에 대해서 검사를 수행 
for level in range(0,max_level+1):
    cnt=0
    visited=[[0]*N for _ in range(N)]
    #모든 좌표를 시작 좌표로 삼고 dfs 탐색
    #탐색한 횟수가 안전지역의 갯수
    for y in range(N):
        for x in range(N):
            if not visited[y][x] and arr[y][x] > level:
                visited[y][x]=True
                cnt+=dfs(y,x,level)

    answer=max(cnt,answer)
#출력
print(answer)