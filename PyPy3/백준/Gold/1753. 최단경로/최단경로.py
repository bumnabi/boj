from heapq import heappop, heappush 

def Dijkstra(start):
    INF=float('inf')
    visited=[False]*(N+1)
    dist=[INF]*(N+1)
    dist[start]=0

    q = [(0,start)]
    while q:
        d,v=heappop(q)
        if visited[v]: continue
        for i,nv in arr[v]:
            new_dist=d+nv
            if new_dist < dist[i]:
                dist[i]=new_dist
                heappush(q,(new_dist, i))
        visited[v]=True

    for i in dist[1:]:
        print(i if i != INF else 'INF')

if __name__=='__main__':
    N,e=map(int,input().split())
    start=int(input())
    arr=[[] for i in range(N+1)]
    for i in range(e):
        u,v,w=map(int,input().split())
        arr[u].append((v,w))
    Dijkstra(start)