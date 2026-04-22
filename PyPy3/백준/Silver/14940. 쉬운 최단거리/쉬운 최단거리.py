#14940 쉬운 최단거리,실버1
from collections import deque

def bfs(arr,y,x):
    dx=[0,0,1,-1]
    dy=[1,-1,0,0]

    que=deque()
    que.append((y,x))
    arr[y][x]=10000

    while que:
        y,x = que.popleft()

        for i in range(4):
            ny=y+dy[i]
            nx=x+dx[i]
            if 0<=ny<h and 0<=nx<w and arr[ny][nx]==1: 
                arr[ny][nx]=arr[y][x]+1
                que.append( (ny,nx))

    for y in range(h):
        for x in range(w):
            if arr[y][x]==1: arr[y][x]=-1
            if arr[y][x] >= 10000: arr[y][x] -= 10000

    for line in arr:
        print(*line)

h,w=map(int,input().split())
arr=[ list(map(int,input().split())) for _ in range(h)]

for y in range(h):
    if 2 in arr[y]:
        s_y=y 
        s_x=arr[y].index(2)
        break

bfs(arr,s_y,s_x)