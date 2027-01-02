from collections import deque

n=int(input())
dq=deque([ i for i in range(1,n+1)])

for i in range(n):
    print(dq.popleft(),end=' ')
    if dq:
        dq.append(dq.popleft())