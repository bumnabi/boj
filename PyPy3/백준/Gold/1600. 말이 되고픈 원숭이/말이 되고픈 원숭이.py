from collections import deque 

def bfs():
    Q=deque()
    Q.append((0,0,0,0))
    vd={}

    ans=MAX=50000
    dy,dx=[-1,1,0,0],[0,0,-1,1]
    dy2,dx2=[-2,-1,1,2,2,1,-1,-2],[1,2,2,1,-1,-2,-2,-1]

    while Q:
        #m1:상하좌우 이동횟수,m2:점프 횟수
        y,x,m1,m2=Q.popleft()
        
        #도착지점에 여러가지 방법으로 도착할 수 있고, 최소값이 answer
        if y==H-1 and x==W-1:
            ans = min(m1+m2,ans)
            continue

        #상하좌우 이동 : 재방문 처리는 좌표와 점프횟수로 구분
        for i in range(4):
            ny,nx=y+dy[i],x+dx[i]
            if 0<=ny<H and 0<=nx<W and arr[ny][nx]==0 and (ny,nx,1,m2) not in vd:
                Q.append((ny,nx,m1+1,m2))
                vd[(ny,nx,1,m2)]=True

        #말 8방향 이동 : 재방문 처리는 좌표와 점프횟수로 구분
        for i in range(8):
            ny,nx=y+dy2[i],x+dx2[i]
            if 0<=ny<H and 0<=nx<W and arr[ny][nx]==0 and (ny,nx,2,m2) not in vd and m2<K:
                Q.append((ny,nx,m1,m2+1))
                vd[(ny,nx,2,m2)]=True

    return (-1 if ans==MAX else ans)

#입력 처리
K=int(input())
W,H=map(int,input().split())
arr=[tuple(map(int,input().split())) for _ in range(H)]
print(bfs())