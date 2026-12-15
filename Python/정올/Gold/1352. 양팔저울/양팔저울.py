N=int(input())
weight=list(map(int,input().split()))

M=int(input())
query=list(map(int,input().split()))

dp=[[0]*40001 for _ in range(N+1)]

def dfs(idx,w):

    if dp[idx][w]: return 
    dp[idx][w]=1

    if idx<N:
        dfs(idx+1,w+weight[idx-1])
        dfs(idx+1,w)
        dfs(idx+1,abs(w-weight[idx-1]))

dfs(0,0)

ans=[]
for q in query:
    ans.append('Y' if dp[N][q] else 'N')

print(*ans)