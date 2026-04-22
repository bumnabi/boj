from collections import deque
def bfs(y,x):
    rtn=0
    Q = deque()
    Q.append((y,x))
    arr[y][x]=2

    dx=[0,0,-1,1]
    dy=[-1,1,0,0]

    while Q:
        y,x=Q.popleft()
        rtn+=1
        # print('>',(y,x),rtn,Q)
        for i in range(4):
            ny,nx = y+dy[i], x+dx[i]
            if 0<=ny<H and 0<=nx<W and arr[ny][nx]==0:
                arr[ny][nx]=2
                Q.append((ny,nx))

    return rtn


if __name__=='__main__':
    H,W,K=map(int,input().split())

    arr=[[0]*W for _ in range(H)]

    for _ in range(K):
        x1,y1,x2,y2=map(int,input().split())
        for y in range(y1,y2):
            for x in range(x1,x2):
                arr[y][x]=1

    ans=[]
    for y in range(H):
        for x in range(W):
            if arr[y][x]==0:
                ans.append(bfs(y,x))

    ans.sort()
    print(len(ans))
    print(*ans)