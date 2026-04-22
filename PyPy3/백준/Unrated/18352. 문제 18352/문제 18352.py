from heapq import heappop,heappush

def dijsktra(start,k):
    INF=float('inf')
    dist=[INF]*(n+1)
    visited=[False]*(n+1)
    q=[ (0,start)]
    dist[start]=0

    while q:
        d,u=heappop(q)

        if visited[u]: continue
        for v in arr[u]:
            new_dist=d+1

            if new_dist < dist[v]:
                dist[v]=new_dist
                heappush(q,(new_dist,v))
        # print(d,v,dist)
    
    is_find=False 
    for i in range(1,n+1):
        if dist[i]==k:
            is_find=True 
            print(i)

    if not is_find:
        print(-1)

if __name__=='__main__':
    n,m,k,x=map(int,input().split())

    arr=[ [] for _ in range(n+1)]
    for _ in range(m):
        u,v=map(int,input().split())
        arr[u].append(v)

    dijsktra(x,k)