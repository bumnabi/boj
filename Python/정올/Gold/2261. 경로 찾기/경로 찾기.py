from collections import deque
import sys
input=sys.stdin.readline

#입력
N,K=map(int,input().split())
arr=[""] + [input().strip() for _ in range(N)]
START,END = map(int,input().split())

# graph 구성 : 1글자만 다른경우 방문가능한 경로로 추가
graph=[[] for _ in range(N+1)]
for i in range(1,N+1):
    for j in range(i+1,N+1):
        cnt=0
        for a,b in zip(arr[i],arr[j]):
            if a!=b:
                cnt+=1
            
            if cnt>1:
                break

        #1글자만 다른경우 그래프 구성
        if cnt==1:
            graph[i].append(j)
            graph[j].append(i)

#bfs 알고리즘으로 탐색
visited = [False]*(N+1)

Q=deque([(START)])
visited[START]=True
parent=[0]*(N+1)
while Q:
    node=Q.popleft()

    #END에 도착하면 종료
    if node==END:
        #경로 역추적 및 출력
        path=[END]
        while parent[node]:
            path.append(parent[node])
            node=parent[node]
        print(*path[::-1])
        break

    for nn in graph[node]:
        if not visited[nn]:
            #Q에 추가, 방문처리,현재 노드의 부모 노드 저장
            Q.append((nn))
            visited[nn]=True
            parent[nn]=node

#경로가 없는 경우
else:
    print(-1)
