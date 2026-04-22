import sys
sys.setrecursionlimit(100100)
input=sys.stdin.readline
print=sys.stdout.write

def dfs(s):
    global cnt
    v[s]=True
    ans[s]=cnt
    cnt+=1
    for i in graph[s]:
        if not v[i]:
            dfs(i)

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

#dfs 
v=[False]*(N+1)
ans=[0]*(N+1)
cnt=1
dfs(R)

#answer
for i in range(1,N+1):
    print(str(ans[i])+'\n')
