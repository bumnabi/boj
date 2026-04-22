import sys 
input = sys.stdin.readline 

N, Q = map(int, input().split())

line = []
for i in range(1, N + 1):
    s, e, _ = map(int, input().split())
    line.append((s, e, i))

parent = [i for i in range(N+1)]
def find(n):
    if n != parent[n]:         
        parent[n] = find(parent[n])
    return parent[n]

def union(a, b):
    a = find(a)
    b = find(b)

    if a < b:
        parent[a] = b 
    else:
        parent[b] = a

line.sort()
start, end, _ = line[0]
for i in range(1, N):
    nxt_start, nxt_end, nxt_idx = line[i]
    if end < nxt_start:        
        start, end = nxt_start, nxt_end
    else:
        idx = line[i - 1][2]
        union(idx, nxt_idx)
        end = max(end, nxt_end)

for _ in range(Q):
    i, j = map(int, input().split())

    if find(i) == find(j):
        print(1)
    else:
        print(0)