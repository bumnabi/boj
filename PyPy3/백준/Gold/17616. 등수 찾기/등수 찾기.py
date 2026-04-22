def dfs(x,graph):
    cnt=0
    visited[x]=True
    for node in graph[x]:
        if not visited[node]:
            cnt+=1
            cnt+=dfs(node,graph)
    return cnt 

if __name__=='__main__':
    N,M,X=map(int,input().split())

    down=[[] for _ in range(N+1)]
    up=[[] for _ in range(N+1)]

    visited=[False]*(N+1)

    for _ in range(M):
        a,b=map(int,input().split())
        down[a].append(b)
        up[b].append(a)

    bottom=N-dfs(X,down)
    top=1+dfs(X,up)

    print(top, bottom)