import sys
from collections import deque 
input=sys.stdin.readline
n=int(input())
for i in range(n):
    cmd=input().strip()
    n=int(input().strip())
    arr=input().strip()[1:-1].split(',')
    queue=deque(arr)

    if n==0:
        queue=[]
        
    isError=False
    r_cnt=0
    for op in cmd:
        if op=='R':
            r_cnt+=1
        elif op=='D':
            if queue:
                if r_cnt%2==0:
                    queue.popleft()
                else:
                    queue.pop() 
            else:
                isError=True 
                break 

    if isError:
        print('error')
    else:
        if r_cnt%2==1: queue.reverse()
        print("["+','.join(queue)+"]")