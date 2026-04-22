from collections import deque

N,M=map(int,input().split())
target=list(map(int,input().split()))

l=list(range(1,N+1))

ans=0
dq=deque(l)
for i in range(M):
    t=target[i]
    
    #오른쪽 방향으로 target를 찾는다. (그래서 popleft)
    dq_cp1=dq.copy()
    t1=0
    while dq_cp1[0]!=t:
        dq_cp1.append(dq_cp1.popleft())
        t1+=1
    dq_cp1.popleft()
    
    #왼쪽 방향으로 target을 찾는다. (그래서 pop)
    dq_cp2=dq.copy()
    t2=0
    while dq_cp2[0]!=t:
        dq_cp2.insert(0,dq_cp2.pop())
        t2+=1
    dq_cp2.popleft()
    
    #둘중에 이동량이 적은 경우를 dq로 재설정하고 ans에 합한다.
    if t1<=t2:
        dq=dq_cp1
        ans+=t1
    else:
        dq=dq_cp2
        ans+=t2

print(ans)
