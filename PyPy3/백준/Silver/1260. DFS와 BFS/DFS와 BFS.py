from collections import defaultdict, deque
n, m, v = map(int, input().split())
adj_list = defaultdict(set)
for _ in range(m):
    s, e = map(int, input().split())
    adj_list[s].add(e)
    adj_list[e].add(s)
   
# 정렬부분 추가
for key in adj_list:
    adj_list[key] = sorted(adj_list[key])

visited1 = [False for _ in range(n+1)]
visited2 = [False for _ in range(n+1)]
    
def DFS(start):
    visited1[start] = True
    print(start, end=' ')
    for i in adj_list[start]:
        if visited1[i] == False:
            DFS(i)
def BFS(start):
    q = deque([start])
    visited2[start] = True
    while q:
        node = q.popleft()
        print(node, end=' ')
        for i in adj_list[node]:
            if visited2[i] == False:
                visited2[i] = True
                q.append(i)

DFS(v)
print()
BFS(v)