from collections import deque
T=int(input())

for _ in range(T):
    N=int(input())
    cvs=[tuple(map(int,input().split())) for _ in range(N+2)]
    v=[False]*(N+2)

    q=deque([cvs[0]])
    v[0]=True

    while q:
        y,x=q.popleft()

        if (y,x)==cvs[-1]:
            print('happy')
            break
        for i, (ny,nx) in enumerate(cvs):
            if v[i]:continue
            dist=abs(y-ny)+abs(x-nx)
            if dist<=1000:
                q.append(cvs[i])
                v[i]=True
    else:
        print('sad')
            