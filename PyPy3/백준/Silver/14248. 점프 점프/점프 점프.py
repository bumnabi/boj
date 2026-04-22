from collections import deque

def bfs(s):
    Q=deque()
    Q.append(s)
    rtn=1
    while Q:
        s=Q.popleft()

        for i in [s+l[s],s-l[s]]:
            if 1<=i<=N and not v[i]:
                v[i]=1
                Q.append(i)
                rtn+=1

    return rtn

N=int(input())
l=[0]+list(map(int,input().split()))
s=int(input())

v=[0]*(N+1)
print(bfs(s))