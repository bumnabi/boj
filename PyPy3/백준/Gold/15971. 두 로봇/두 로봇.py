import sys 
from collections import deque
input = sys.stdin.readline 

def bfs():
    V=[False]*(N+1)
    Q=deque([(S,0,0)])
    V[S]=True

    while Q:
        u,dist,m_e=Q.popleft()
        if u==E: return dist-m_e

        for u,e in graph[u]:
            if not V[u]:
                Q.append((u,dist+e,max(m_e,e)))
                V[u]=True
    return 0

N,S,E=map(int,input().split())
graph=[[] for _ in range(N+1)]

for _ in range(N-1):
    s,e,d = map(int,input().split())
    graph[s].append((e,d))
    graph[e].append((s,d))

print(bfs())