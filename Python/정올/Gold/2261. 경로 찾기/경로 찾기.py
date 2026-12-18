from collections import deque
import sys
input=sys.stdin.readline

N,K=map(int,input().split())

arr=[""] + [input() for _ in range(N)]
START,END = map(int,input().split())

# graph 구성 , 1글자만 다른경우 방문가능한 경로
graph=[[] for _ in range(N+1)]
for i in range(1,N+1):
    for j in range(i+1,N+1):
        cnt=0
        for a,b in zip(arr[i],arr[j]):
            if a!=b:
                cnt+=1
            
            if cnt>1:
                break

        if cnt==1:
            graph[i].append(j)
            graph[j].append(i)

ans=[]
visited = [False]*(N+1)

Q=deque([(START,[START])])
visited[START]=True

while Q:
    node,path=Q.popleft()
    if node==END:
        print(*path)
        break

    for nn in graph[node]:
        if not visited[nn]:
            Q.append((nn,path+[nn]))
            visited[nn]=True
else:
    print(-1)
