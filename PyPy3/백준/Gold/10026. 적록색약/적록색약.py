from collections import deque 

def bfs(y,x,color,rg_blind_check):
    que=deque()

    que.append((y,x))
    visited[y][x]=True 

    while que:
        y,x = que.popleft()

        for dy,dx in zip([-1,1,0,0],[0,0,-1,1]):
            ny=y+dy
            nx=x+dx

            if 0<=ny<n and 0<=nx<n and not visited[ny][nx]:
                #color와 같은 색상이거나 적록색약인 경우 RG구분 없음
                if arr[ny][nx]==color or ( rg_blind_check and arr[ny][nx] in 'RG'):
                    que.append((ny,nx))
                    visited[ny][nx]=True

    return 1

n=int(input())
arr=[]
for i in range(n):
    arr.append(list(input()))

ans=[0,0]
mode=[False,True]
for i in [0,1]:
    visited=[[False]*n for _ in range(n)]
    for y in range(n):
        for x in range(n):
            if not visited[y][x]:
                ans[i]+=bfs(y,x,arr[y][x],mode[i] and arr[y][x]!='B')

print(*ans)