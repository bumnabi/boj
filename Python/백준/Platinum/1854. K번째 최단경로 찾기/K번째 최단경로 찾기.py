import sys 
from heapq import heappop,heappush

def di():
    q=[(0,1)]
    dist=[[] for _ in range(n+1)]
    dist[1].append(0)

    while q:
        d,u=heappop(q)
        for nv,nd in edge[u]:
            cost=d+nd
            if len(dist[nv]) < k:
                heappush(q,(cost,nv))
                heappush(dist[nv],-cost)
            elif cost < -dist[nv][0]:
                heappop(dist[nv])
                heappush(dist[nv],-cost)
                heappush(q,(cost,nv))

    for i in range(1,n+1):
        if len(dist[i])==k:
            print(-dist[i][0])
        else:
            print(-1)

if __name__=='__main__':
    # 1 ≤ n ≤ 1000, 0 ≤ m ≤ 2000000, 1 ≤ k ≤ 100
    n,m,k=map(int,sys.stdin.readline().strip().split())
    edge=[ [] for _ in range(n+1)]
    for _ in range(m):
        u,v,w=map(int,sys.stdin.readline().strip().split())
        edge[u].append((v,w))

    di()