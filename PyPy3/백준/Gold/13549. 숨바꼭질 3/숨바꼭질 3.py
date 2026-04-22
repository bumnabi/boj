from collections import deque
MAX=100001
def bfs(S,E):
    v=[False]*MAX
    v[S]=True
    Q=deque()
    Q.append((S,0))
    while Q:
        X,cnt=Q.popleft()
        if X==E: return cnt 

        for i,next in enumerate([2*X,X-1,X+1]):
            if 0<=next<MAX and not v[next]:
                v[next]=True
                if i==0:
                    Q.append((next,cnt))
                else:
                    Q.append((next,cnt+1))
    return False

S,E=map(int,input().split())
print(bfs(S,E))