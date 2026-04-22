
import heapq

def prim():
    visited = [False] * (N)
    que = [(0, 0)]
    cnt,ans = 0, 0

    while que:
        weight, node = heapq.heappop(que)

        if visited[node]: continue
        visited[node] = True
        ans += weight
        cnt += 1

        if cnt == N: break
        for next_w, next_n in graph[node]:
            if not visited[next_n]:
                heapq.heappush(que, (next_w, next_n))

    print(f'{ans:0.2f}')

N=int(input())
l=[tuple(map(float,input().split())) for _ in range(N)]
graph=[[] for _ in range(N)]

for i in range(N):
    for j in range(i+1,N):
        x=(l[i][0]-l[j][0])**2 + (l[i][1]-l[j][1])**2
        x=x**0.5
        graph[i].append((x,j))
        graph[j].append((x,i))

prim()
