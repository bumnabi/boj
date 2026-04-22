from collections import deque

#bfs 탐색
def bfs(start,end,path,visited):
    que=deque()

    que.append(start)
    path[start]= start
    visited[start]=0

    while que:
        pos=que.popleft()

        if pos==end:
            return visited[end]

        for next in [pos-1,pos+1,pos*2]:
            if 0<=next<=MAX and visited[next]==-1:
                visited[next]=visited[pos]+1
                #이전 위치를 저장한다
                path[next]= pos
                que.append(next)
    return 0

#입력 및 bfs 탐색
S,E=map(int,input().split())
MAX=100000
path={} #나의 이전 위치를 기억
#방문했었는지 기억하고 현재 위치까지 오는데 이동횟수를 저장
visited=[-1]*(MAX+1)
bfs(S,E,path,visited)

answer=[]
#END위치로 부터 역으로 시작까지 거쳐온 위치를 구한다
pos=E
while pos!=S:
    answer.append(pos)
    pos=path[pos]
answer.append(S)

#결과 출력
print(visited[E])
print(*answer[::-1])