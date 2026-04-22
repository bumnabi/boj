#2668 숫자고르기, 골드 V

from sys import stdin, stdout

#global variable init 
DEBUG = False 
answer = []
graph=[0]

#input data
n = int(stdin.readline().rstrip())
for i in range(n):
    graph.append(int(stdin.readline().rstrip()))

#dfs 탐색 
#return 값 : start node로 순환되면 True, 그렇지 않으면 False
def dfs(path, node,start_node):
    if DEBUG: print(f'dfs {node}')

    path.append(node)
    visited[node] = True 

    next_node = graph[node]
    if start_node == next_node: 
        return True
    if not visited[next_node]:
        return dfs(path, next_node, start_node) 

    return False 

#1부터 n범위까지 탐색
answer = []
visited_ori = [False]*(n+1)
for i in range(1,n+1):
    if not visited_ori[i]:
        #전역변수 초기화 및 dfs 호출
        visited = visited_ori.copy()
        nodes = []
        if dfs(nodes,i,i):
            answer += nodes 
            if DEBUG: print(f'dfs({i}) return {answer}')
            visited_ori = visited.copy()
        else:
            visited_ori[i] = True 

#중복제거 
# answer = list(set(answer))
#정렬 및 출력
answer.sort()
print(len(answer))
for i in answer:
    print(i)
