from collections import deque 

def bfs(start):
    que=deque()

    for i in range(N):
        que.append( arr[i] )
    visited=[False]*(N+1)
    visited[start]=True

    if arr[0]!=1: return False 
    
    idx=1 
    while que:
        cur=que.popleft()
        for next in graph[cur]:
            if visited[next]==False:
                if arr[idx] not in graph[cur]:
                    #print( 'fail', idx, arr[idx], graph[cur])
                    return False 
                idx+=1                
                visited[next]=True

    return True 

N=int(input())
graph=[[] for i in range(N+1)]
for _ in range(1,N):
    a,b=map(int,input().split())
    graph[a].append(b)
    graph[b].append(a)
arr=list(map(int,input().split()))

print(1 if bfs(1) else 0)