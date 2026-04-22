import sys

def dfs( no, y,x):
    v[y][x]=no
    ny,nx=y+dy[d[arr[y][x]]],x+dx[d[arr[y][x]]]
    #방문한적 없으면 재귀호출
    if v[ny][nx]==-1:
        if dfs(no,ny,nx):  return True
    #현재 번호와 동일하면 safe zone 추가상황
    elif v[ny][nx]==no:
        return True
    #기존 safezone에 연결된 상황이면 기존 번호를 채운다
    v[y][x]=v[ny][nx]

    return False

sys.setrecursionlimit(100000)
#입력 처리
H,W=map(int,input().split())
arr=[input() for _ in range(H)]
v=[[-1]*W for _ in range(H)]
d={'U':0,'D':1,"L":2,"R":3}
dy,dx=[-1,1,0,0],[0,0,-1,1]

#방문한적이 없는 좌표면 dfs 탐색
#dfs 탐색할 때 visited[][]에 safe zone의 번호를 채운다.
#ans값을 safe zone번호로 활용
ans=0
for y in range(H):
    for x in range(W):
        if v[y][x]==-1:
            if dfs(ans,y,x): 
                ans+=1

print(ans)