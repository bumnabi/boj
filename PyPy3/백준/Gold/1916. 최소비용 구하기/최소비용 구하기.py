from heapq import heappop, heappush

def bfs(start):
    q = [(0,start)]

    while q:
        d,v = heappop(q)
        if visited[v]: continue

        visited[v]=True
        for i,nv in node[v]:
            distance=d+nv
            if  distance<dist[i] :
                dist[i]=distance
                heappush(q, (distance,i))

if __name__=='__main__':
    n=int(input())
    m=int(input())

    node=[[] for _ in range(n+1)]
    dist=[float('inf')]*(n+1)
    visited =[False]*(n+1)

    for i in range(m):
        s,e,c=map(int,input().split())
        node[s].append((e,c))

    start,end = map(int,input().split())
    bfs(start)
    print(dist[end])