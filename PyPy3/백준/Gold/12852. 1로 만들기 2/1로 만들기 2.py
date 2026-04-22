from collections import deque

N=int(input())
V=[False]*(1000001)

def bfs(s):
    Q=deque([s])
    min_pos=10**6
    while Q:
        pos=Q.popleft()

        if pos==1:
            break

        if pos%3==0 and not V[pos//3]:
            V[pos//3]=pos
            Q.append(pos//3)
        
        if pos%2==0 and not V[pos//2]:
            V[pos//2]=pos
            Q.append(pos//2)

        if pos-1>=1 and not V[pos-1]:
            V[pos-1]=pos
            Q.append(pos-1)
    i=1
    ans=[1]
    while(V[i]!=s):
        ans.append(V[i])
        i=V[i]

    ans.append(s)

    print(len(ans)-1)
    print(*ans[::-1])

if N==1:
    print(0)
    print(1)
else:
    bfs(N)