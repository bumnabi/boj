import sys
input = sys.stdin.readline
print = sys.stdout.write

def find(x):
    while x != p[x]:
        p[x] = p[p[x]]
        x = p[x]
    return p[x]

def union(x, y):
    x, y = find(x), find(y)
    if x == y: return
    if r[x] < r[y]: x, y = y, x
    p[y] = x
    r[x] += r[y]

def dfs(n):
    visited[n] = 1
    s = [n]
    while s:
        v = s.pop()
        for w in g[v]:
            if not visited[w]:
                an[w] = v
                s.append(w)
                visited[w] = 1

n = int(input())
n += 1
g = [[] for _ in range(n)]
for _ in range(n-2):
    u, v = map(int, input().split())
    g[u].append(v)
    g[v].append(u)

an = [0] * n
visited = [0] * n
dfs(1)


p = [i for i in range(n)]
r = [1 for i in range(n)]
isin = [0] * n
Q = int(input())
for _ in range(Q):
    ans = 0
    k, *s = map(int, input().split())
    for i in range(k): isin[s[i]] = 1
    for node in s:
        if isin[an[node]]: union(node, an[node])
    for node in s:
        if p[node] == node: ans += (r[node] * (r[node] - 1)) // 2
        p[node] = node
        r[node] = 1
    for i in range(k): isin[s[i]] = 0
    print(str(ans) + '\n')