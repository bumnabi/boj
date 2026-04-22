from collections import deque

def bfs():
    v=[[10**9]*N for _ in range(N)]
    v[0][0]=0
    Q=deque([(0,0,0)])

    dy,dx=[-1,1,0,0],[0,0,-1,1]
    ans=10**10
    while Q:
        y,x,dist=Q.popleft()
        if (y,x)==(N-1,N-1):
            ans=min(ans,dist)
            continue

        for i in range(4):
            ny,nx=y+dy[i],x+dx[i]
            if 0<=ny<N and 0<=nx<N:
                nd = dist+ 1-int(arr[ny][nx])
                if v[ny][nx] > nd:
                    v[ny][nx] = nd
                    if arr[ny][nx]=='1':
                        Q.appendleft((ny,nx,nd))
                    else:
                        Q.append((ny,nx,nd))

    return ans

N=int(input())
arr=[list(input()) for _ in range(N)]
print(bfs())