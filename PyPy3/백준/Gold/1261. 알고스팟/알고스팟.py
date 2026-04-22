from collections import deque 
#bfs 탐색 (width,height,미로 정보)
def bfs(W,H,maze):
    Q=deque()
    Q.append((0,0,0))

    INF=10**10
    cnt=[[INF]*W for _ in range(H)]
    cnt[0][0]=0

    dy=[-1,1,0,0]
    dx=[0,0,-1,1]

    while Q:
        y,x,c=Q.popleft()

        #상하좌우 4개 방향 탐색
        for i in range(4):
            ny=y+dy[i]
            nx=x+dx[i]

            # 좌표가 유효하고, 
            if 0<=ny<H and 0<=nx<W:
                nc=c+ maze[ny][nx]
                # 기존길보다 단축길이면 재탐색하도록 cnt를 비교
                if nc<cnt[ny][nx]:
                    cnt[ny][nx]=nc
                    if maze[ny][nx]:
                        Q.append((ny,nx,nc))
                    else:
                        Q.appendleft((ny,nx,nc))

    return cnt[H-1][W-1]

#input & init
W,H=map(int,input().split())
maze=[]
for _ in range(H):
    maze.append(list(map(int,list(input()))))

#call bfs & print result
print(bfs(W,H,maze))