from collections import deque

def check_color(y,x):
    nums=set(list(range(1,8)))
    used=set()
    for i in range(6):
        ny,nx=y+dy[i], x+dx[i]

        if 0<=ny<N and 0<=nx<N and arr[ny][nx]=='X' and visited[ny][nx]!=-1:
            used.add(visited[ny][nx])

    nums=list(nums-used)
    nums.sort()

    return nums[0]

def bfs(y,x):
    Q=deque()
    Q.append((y,x))
    visited[y][x]=1
    while Q:
        y,x = Q.popleft()

        for i in range(6):
            ny,nx=y+dy[i], x+dx[i]
            if 0<=ny<N and 0<=nx<N and arr[ny][nx]=='X' and visited[ny][nx]==-1:
                c=check_color(ny,nx)
                visited[ny][nx]=c
                Q.append((ny,nx))

N=int(input())
arr=[list(input()) for _ in range(N)]

visited=[[-1]*N for _ in range(N)]
dy,dx=[-1,-1,0,1,1,0],[0,1,1,0,-1,-1]
ans=0
for y in range(N):
    for x in range(N):
        if arr[y][x]=='X' and visited[y][x]==-1:
            bfs(y,x)

    ans=max(max(visited[y]),ans)

print(min(ans,3))