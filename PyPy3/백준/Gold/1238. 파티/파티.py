from heapq import heappop, heappush

def dijkstra(s,dist):
    visited = [False] * (N+1)
    q = [(0, s)]
    dist[s] = 0

    while q:
        d, v = heappop(q)

        #print(f'pop {d} {v}')

        if visited[v]:
            continue

        visited[v] = True
        for i, nv in graph[v]:
            distance = d + nv
            if distance < dist[i]:
                dist[i] = distance
                heappush(q, (distance, i))

# input & init
INF = 10 ** 9
N,M,X = map(int,input().split())

graph = [[] for _ in range(N+1)]
for _ in range(M):
    u, v, w = map(int, input().split())
    graph[u].append((v, w))

# dijkstra from X to other nodes
x_dist = [INF] * (N+1)
dijkstra(X,x_dist)

# dijkstra from i to X
for i in range(1,N+1):
    temp_dist = [INF] * (N+1)
    dijkstra(i,temp_dist)
    x_dist[i] += temp_dist[X]
    if x_dist[i]>=INF: x_dist[i]=0

#print answer
print( max(x_dist[1:]) )