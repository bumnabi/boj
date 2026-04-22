from collections import deque
import sys
input=sys.stdin.readline
dq=deque()
for _ in range(int(input())):
    l=list(map(int,input().split()))
    a,b=l[0],l[-1]
    if a==1:
        dq.appendleft(b)
    elif a==2:
        dq.append(b)
    elif a==3:
        print(dq.popleft() if dq else -1)
    elif a==4:
        print(dq.pop() if dq else -1)
    elif a==5:
        print(len(dq))
    elif a==6:
        print(0 if dq else 1)
    elif a==7:
        print(dq[0] if dq else -1)
    elif a==8:
        print(dq[-1] if dq else -1)