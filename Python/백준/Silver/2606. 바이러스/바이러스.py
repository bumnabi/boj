#2606 바이러스, 실버 3

#전역변수 초기화 및 입력
DEBUG = False
n = int(input())
m = int(input())

graph=[ [] for _ in range(n+1)]
visited = [False]*(n+1)

for i in range(m):
    u,v = map(int,input().split())
    graph[u].append(v)
    graph[v].append(u)

if DEBUG: print('graph:',graph)

#dfs 함수 
#return : 연결된 node 갯수
def dfs(node):
    cnt = 1 
    visited[node] = True 
    if DEBUG: print(f'dfs({node})')

    for node in graph[node]:
        if not visited[node]:
            cnt += dfs(node)

    return cnt

#1번 컴퓨터는 수에서 뺀다.그래서 -1
print(dfs(1)-1)