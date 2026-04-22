from collections import deque
def bfs(y,x):
    Q=deque()
    Q.append((y,x))
    visited[y][x]=1
    dy,dx=[-1,1,0,0],[0,0,-1,1]
    cnt=1
    while Q:
        y,x=Q.popleft()
        #print('dfs',y,x,cnt)

        for i in range(4):
            ny,nx=y+dy[i],x+dx[i]
            if 0<=ny<H and 0<=nx<W:
                if arr[ny][nx] and not visited[ny][nx]:
                    cnt+=1
                    Q.append((ny,nx))
                    visited[ny][nx]=1

    return cnt

H,W=map(int,input().split())
arr=[list(map(int,input().split())) for _ in range(H)]
visited=[[0]*W for _ in range(H)]

ans_cnt=0
ans_max=0
for y in range(H):
    for x in range(W):
        if not visited[y][x] and arr[y][x]:
            rtn=bfs(y,x)
            ans_max=max(ans_max,rtn)
            ans_cnt+=1
            #print((y,x),ans_cnt,rtn)
print(ans_cnt)
print(ans_max)