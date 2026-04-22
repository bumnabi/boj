import sys 

def bellman_ford(n,m):
    INF=float('inf')
    cost=[-INF]*(n+1)
    path=[0 for _ in range(n+1)]
    cost[1]=0
    path[1]=0

    for i in range(1,n+1):
        for s,e,c in edge:

            if cost[s]==-INF: continue 

            next_cost=cost[s]+c 
            if next_cost > cost[e]:
                cost[e]=next_cost
                path[e]=s

                if i==n:
                    cost[e]= INF

        # print(path)
        # print(cost)

    if cost[n]==INF:
        print(-1)
    else:
        node=n
        ans=[n]
        while True:
            ans.append(path[node])
            node=path[node]
            if path[node]==0:
                break
        print(*ans[::-1])

if __name__=='__main__':
    n,m=map(int,sys.stdin.readline().strip().split())
    edge=[]
    for _ in range(m):
        s,e,c=map(int,sys.stdin.readline().strip().split())
        edge.append((s,e,c))

    bellman_ford(n,m)