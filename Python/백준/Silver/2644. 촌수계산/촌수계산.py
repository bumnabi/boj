#2644 촌수, 실버 2

#전역변수 초기화 및 입력
DEBUG = False
n = int(input())
p1,p2 = map(int,input().split())

m = int(input())
graph=[ [] for _ in range(n+1)]
visited = [False]*(n+1)

for i in range(m):
    u,v = map(int,input().split())
    graph[u].append(v)
    graph[v].append(u)

if DEBUG: print('graph:',graph)

#dfs 함수 
#return : target person 찾으면 True, 못 찾으면 False
def dfs(node,target):
    global ans 
    ans += 1 
    visited[node] = True 
    if DEBUG: print(f'dfs({node},{target})')

    for next_node in graph[node]:
        if next_node == target:
            if DEBUG: print(f'dfs {target} found!')
            return True
        elif not visited[next_node]:
            if dfs(next_node,target):
                return True 

    ans -= 1
    return False

#dfs 탐색 및 결과 출력
ans = 0
if dfs(p1,p2):
    print(ans)
else:
    print(-1)