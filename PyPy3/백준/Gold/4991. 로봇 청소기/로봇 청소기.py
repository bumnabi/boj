from itertools import permutations
from collections import deque

#청소기와 먼지 위치를 찾아서 l에 추가한다. 청소기는 항상 0번에 추가
def find_items(l):
    for y in range(H):
        for x in range(W):
            if arr[y][x]=='o': 
                l.insert(0,(y,x))
            elif arr[y][x]=='*':
                l.append((y,x))

#bfs탐색을 하여 visited list에 distance를 업데이트한다
def bfs(y,x,v):
    Q=deque([(y,x,0)])
    v[y][x]=True
    dy,dx=[-1,1,0,0],[0,0,-1,1]
    while Q:
        y,x,d=Q.popleft()

        for i in range(4):
            ny,nx=y+dy[i],x+dx[i]

            if 0<=ny<H and 0<=nx<W and arr[ny][nx] !='x' and not v[ny][nx]:
                v[ny][nx]=d+1
                Q.append((ny,nx,d+1))

def update_distance_tbl(tbl,N,items):
    for i in range(N):
        V=[[0]*W for _ in range(H)]
        bfs(items[i][0],items[i][1],V)
        for j in range(N):
            if i==j: continue
            y,x=items[j]
            tbl[i][j]=V[y][x]
            #j item까지의 거리가 0이면 격리된 방에 있으므로 -1을 출력
            if V[y][x]==0:
                return False

    return True

#입력 및 결과 출력
while True:
    W,H=map(int,input().split())
    if W+H==0: break
    arr=[list(input()) for _ in range(H)]
    items=[]
    find_items(items)
    
    #N개의 item에 대해서 각 각 bfs 탐색 수행하여 distance_table을 구성
    #distance_tbl[i][j] 는 item i에서 j까지의 최단거리 정보
    N=len(items)
    dist_tbl=[[0]*N for _ in range(N)]
    if update_distance_tbl(dist_tbl,N,items):
        ans=10**10
        # 모든 경우의 순열을 구하고 해당 순서로 이동하고 이동 거리를 계산한다
        for perm in permutations(range(1,N)):
            perm=tuple([0])+perm   # 시작은 항상 0번 청소기 위치
            temp=0
            for i in range(N-1):
                j,k=perm[i],perm[i+1]
                temp+=dist_tbl[j][k]
            ans=min(ans,temp)
    else:
        ans=-1

    print(ans)