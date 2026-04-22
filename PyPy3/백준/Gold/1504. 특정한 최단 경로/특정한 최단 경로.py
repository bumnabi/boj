from heapq import heappop as hpop, heappush as hpush
mii=lambda :map(int,input().split())
INF=float('inf')

def dijkstra(start):
    dist=[INF]*(N+1)
    pq=[]
    hpush(pq,(0,start))
    dist[start]=0

    while pq:
        d,u=hpop(pq)

        if d!=dist[u]: continue
        
        for v,w in graph[u]:
            nd=d+w
            if dist[v] > nd:
                dist[v]=nd
                hpush(pq,(nd,v))

    return dist

N,E=mii()
graph=[[] for _ in range(N+1)]

for i in range(E):
    a,b,c=mii()
    graph[a].append((b,c))
    graph[b].append((a,c))

A,B=mii()

dist1=dijkstra(1)
distA=dijkstra(A)
distB=dijkstra(B)
#case1 1-A-B-N
ans1=dist1[A]+distA[B]+distB[N]
#case2 1-B-A-N
ans2=dist1[B]+distB[A]+distA[N]

ans=min(ans1,ans2)
print(ans if ans < INF else -1)