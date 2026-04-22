import sys 
from collections import deque

def bfs(start):
    visited = [False]*(n+1)
    rtn=1 
    q=deque()
    q.append(start)
    visited[start]=True 

    while q:
        node=q.popleft()

        for next in arr[node]:
            if visited[next]: continue

            visited[next]=True
            q.append(next)
            rtn+=1 

    return rtn

if __name__=='__main__':
    read=sys.stdin.readline
    n,m=map(int,read().strip().split())

    arr=[ [] for _ in range(n+1)]
    for _ in range(m):
        u,v=map(int,read().strip().split())
        arr[v].append(u)

    max_cnt=0
    ans=[]
    for i in range(1,n+1):
        rtn=bfs(i)

        if rtn>max_cnt:
            max_cnt=rtn 
            ans.clear()
            ans.append(i)
        elif rtn==max_cnt:
            ans.append(i)

    print(*ans)