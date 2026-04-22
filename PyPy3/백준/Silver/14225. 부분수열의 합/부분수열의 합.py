n = int(input())
s = list(map(int, input().split()))
visited = [0] * (sum(s)+2)

def dfs(v, total):
    if v == n: return
    
    visited[total+s[v]] = 1
    dfs(v+1, total+s[v])
    dfs(v+1, total)

dfs(0, 0)
print(visited[1:].index(0)+1)