import copy 
from itertools import combinations

def dfs(y,x,arr2):
    if arr2[y][x]!=2: return 
    # 0이면 2로 변경하고 상하좌우 dfs탐색
    for i in range(4):
        ny,nx=y+dy[i], x+dx[i]

        if 0<=ny<H and 0<=nx<W:
            if arr2[ny][nx]==0:
                arr2[ny][nx]=2
                dfs(ny,nx,arr2)

#sol() 함수
def sol():
    #virus와 벽을 세울 후보인 빈 공간의 좌표를 구한다.
    virus=[]
    space=[]
    for y in range(H):
        for x in range(W):
            if arr[y][x]==2: virus.append((y,x))
            if arr[y][x]==0: space.append((y,x))

    #벽을 세울 수 있는 모든 조합을 구한다. 
    ans=0
    for yxs in combinations(space,3):
        # 조합된 값을 벽 1로 설정
        for y,x in yxs:
            arr[y][x]=1
        
        # arr의 복사하고 dfs 탐색한다. 
        arr2=copy.deepcopy(arr)
        for y,x in virus:
            dfs(y,x,arr2)

        # 임시 벽을 원복
        for y,x in yxs:
            arr[y][x]=0
        
        # 안전공간 수를 구한다
        cnt=0
        for row in arr2:
            cnt+=row.count(0)

        # 최대값을 설정
        ans=max(ans,cnt)
    return ans 

#입력 및 전연변수 초기화
H,W=map(int,input().split())
arr=[list(map(int,input().split())) for _ in range(H)]
dy,dx=[-1,1,0,0],[0,0,-1,1]

#solution 함수 호출
print(sol())