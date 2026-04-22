from heapq import heappop, heappush

def bfs(n):
    arr=[]
    inf=float('inf')
    dist = [[inf]*(n) for _ in range(n)]
    for i in range(n):
        arr.append(list(map(int,input().split())))
    
    q = [(arr[0][0],(0,0))]

    while q:
        d,(y,x) = heappop(q)

        dy=[-1,1,0,0]
        dx=[0,0,-1,1]

        for i in range(4):
            ny=y+dy[i]
            nx=x+dx[i]

            if 0<=ny<n and 0<=nx<n:
                cost=d + arr[ny][nx]
                if dist[ny][nx] > cost:
                    dist[ny][nx]=cost
                    heappush(q,(cost,(ny,nx)))

    return dist[n-1][n-1]

if __name__=='__main__':

    cnt=1
    while True:
        n=int(input())
        if n==0:
            break

        print(f'Problem {cnt}: {bfs(n)}')
        cnt+=1