from collections import deque

def bfs(s_y,s_x):
    dx=[1,2,2,1,-1,-2,-2,-1]
    dy=[-2,-1,1,2,2,1,-1,-2]
    que=deque()

    visited[s_y][s_x]=0
    que.append((s_y,s_x,0))

    while que:
        y,x,cnt=que.popleft()

        if y==dest_y and x==dest_x:
            return
        
        for i in range(8):
            nx=x+dx[i]
            ny=y+dy[i]

            if 0<=nx<m and 0<=ny<m and visited[ny][nx]>cnt+1:
                visited[ny][nx]=cnt+1
                que.append((ny,nx,cnt+1))

n=int(input())
for _ in range(n):
    m=int(input())
    visited=[[10000000]*m for _ in range(m)]

    start_y,start_x=map(int,input().split())
    dest_y,dest_x=map(int,input().split())
    bfs(start_y,start_x)

    print(visited[dest_y][dest_x])