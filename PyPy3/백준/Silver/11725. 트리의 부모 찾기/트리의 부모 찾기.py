import sys 
sys.setrecursionlimit(100000)

def dfs(n):
    visited[n]=True 
    for i in tree[n]:
        if not visited[i]:
            parent[i]=n
            dfs(i)

if __name__=='__main__':
    #input & init
    n=int(input())
    tree=[[] for _ in range(n+1)]
    visited=[False]*(n+1)
    parent=[0]*(n+1)

    for _ in range(n-1):
        a,b=map(int,input().split())
        tree[a].append(b)
        tree[b].append(a)

    # call dfs
    dfs(1)
    # print result
    print(*parent[2:],sep='\n')