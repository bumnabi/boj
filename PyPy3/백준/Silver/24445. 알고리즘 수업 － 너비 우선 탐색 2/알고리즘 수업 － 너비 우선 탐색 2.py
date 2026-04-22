import sys
from collections import deque 

sys.setrecursionlimit(100100)
input=sys.stdin.readline
print=sys.stdout.write

def bfs(s):
    Q=deque([s])
    v[s]=True
    cnt=1

    while Q:
        u = Q.popleft()
        ans[u]=cnt
        cnt+=1

        for i in graph[u]:
            if not v[i]:
                v[i]=True
                Q.append(i)
#input
N,M,R=map(int,input().split())
graph=[[] for _ in range(N+1)]

for _ in range(M):
    u,v=map(int,input().split())
    graph[u].append(v)
    graph[v].append(u)

#sort
for i in range(1,N+1):
    graph[i].sort(reverse=True)

#bfs 
v=[False]*(N+1)
ans=[0]*(N+1)
cnt=1
bfs(R)

#answer
for i in range(1,N+1):
    print(str(ans[i])+'\n')
