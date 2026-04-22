#11724 연결 요소의 개수, 실버2

#input and init globar variables
DEBUG = False 
n,m = map(int,input().split())

visited = [False]*(n+1)
arr = [[] for _ in range(n+1)] 

for i in range(m):
    u,v = map(int,input().split())
    arr[u].append(v)
    arr[v].append(u)

if DEBUG: print(arr)

#dfs 탐색 : return 값은 탐색한 node의 개수 
def dfs(i):
    cnt = 1
    visited[i] = True 
    if DEBUG: print(f'dfs {i}')
    for node in arr[i]:
        if not visited[node]:
            cnt += dfs(node)

    return cnt 

#방문하지 않은 node를 dfs 탐색한다.
answer = 0 
for node in range(1,n+1):
    if not visited[node]:
        cnt = dfs(node)
        if DEBUG: print('- node cnt',cnt)

        answer += 1 

#결과 출력
print( answer)