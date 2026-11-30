import sys
from collections import deque

input=sys.stdin.readline
print=sys.stdout.write

#L:마지막 가로등 (가로등개수=L+1)
#N=켜진가로등 수
#K=출력개수(작은것부터 K개)
L,N,K=map(int,input().split())
light=list(map(int,input().split()))

#마지막 가로등 L이 무지막지하게 크기 때문에 list로 visited를 선언할 수 없다.
#최대  k개 만큼만 답을 구하면 되기 때문에 visited를 dictionary로 관리하고
#K개가 될때 bfs 탐색을 그만해도 된다.
visited={}
Q=deque()

#가로등 위치를 Q에 추가 어둡기 0
for i in light:
    visited[i]=True
    Q.append((i,0))

#bfs 탐색
ans=[]
while Q:
    idx,dark=Q.popleft()
    ans.append(dark)
    if len(ans)>=K: break

    for d in (1,-1):
        nd=idx+d

        if 0<=nd<=L and nd not in visited:
            visited[nd]=True
            Q.append((nd,dark+1))

#정렬 후 어둡기 순으로 K개 출력
ans.sort()
for i in ans[:K]:
    print(f'{i}\n')