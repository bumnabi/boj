from collections import deque

# y,x 좌표를 출발점으로 하는 bfs 탐색, 
# return 값은 출발점 (y,x)로 부터 가장 먼 지점에 도착한 시간
def bfs(y,x):
    Q=deque([(y,x,0)])
    visited[y][x]=True

    dy=[-1,1,0,0]
    dx=[0,0,-1,1]

    while Q:
        y,x,h=Q.popleft()
        for i in range(4):
            ny,nx=y+dy[i], x+dx[i]

            if 0<=ny<H and 0<=nx<W and not visited[ny][nx] and arr[ny][nx]=='L':
                visited[ny][nx]=True
                Q.append((ny,nx,h+1))

    return h

#모든 'L'을 출발점으로 bfs() 탐색을 하고 가장 긴 거리를 구하면 정답.
H,W=map(int,input().split())
arr=[list(input()) for _ in range(H)]

ans=0
#입력 지도에서 'L'을 출발점으로 bfs 탐색
for y in range(H):
    for x in range(W):
        if arr[y][x]=='L':
            visited=[[False]*W for _ in range(H)]
            ans=max(ans,bfs(y,x))

print(ans)

