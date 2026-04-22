from collections import deque

def bfs(s):
    Q=deque()
    Q.append(s)
    
    v[s]=0

    while Q:
        s=Q.popleft()

        if s==G: return True
        for i in [s+U,s-D]:
            if 1<=i<=F and v[i]==-1:
                v[i]=v[s]+1
                Q.append(i)
    return False

F,S,G,U,D=map(int,input().split())
v=[-1]*(F+1)
print( v[G] if bfs(S) else 'use the stairs' )