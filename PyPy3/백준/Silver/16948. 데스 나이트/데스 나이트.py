from collections import deque

def bfs(y,x,dst_y,dst_x):
    Q=deque()
    Q.append((y,x,0))

    while Q:
        y,x,d=Q.popleft()

        if y==dst_y and x==dst_x:
            return d

        next = ((y-2,x-1),(y-2,x+1),(y,x-2),(y,x+2),(y+2,x-1),(y+2,x+1))
        for ny,nx in next:
            if 0<=ny<N and 0<=nx<N and not visited[ny][nx]:
                Q.append((ny,nx,d+1))
                visited[ny][nx]=1
    
    return -1

N=int(input())
y1,x1,y2,x2=map(int,input().split())
visited=[[0]*N for _ in range(N)]

print(bfs(y1,x1,y2,x2))