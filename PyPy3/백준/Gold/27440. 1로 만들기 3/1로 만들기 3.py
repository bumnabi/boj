from collections import deque

N=int(input())
V={}

def bfs(s):
    Q=deque([s])
    while Q:
        pos=Q.popleft()

        if pos==1: break

        for i in [3,2]:
            mok,r=divmod(pos,i)
            if r==0 and not mok in V:
                V[mok]=pos
                Q.append(mok)

        np=pos-1
        if np>=1 and not np in V:
            V[np]=pos
            Q.append(np)
    
    i=1
    ans=[1]
    while(V[i]!=s):
        ans.append(V[i])
        i=V[i]

    return len(ans)

print(0 if N==1 else bfs(N))