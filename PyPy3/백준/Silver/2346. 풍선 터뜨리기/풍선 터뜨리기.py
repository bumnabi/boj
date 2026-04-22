from collections import deque

N=int(input())
l=list(map(int,input().split()))
dq=deque([(i+1,v) for i,v in enumerate(l)])

while dq:
    idx, move = dq.popleft()
    print(idx, end=' ')

    if move > 0:
        dq.rotate(-move+1)
    else:
        dq.rotate(-move)