import heapq 
import sys

num=[]
for _ in range(int(input())):
    n=int(sys.stdin.readline().strip())
    if n==0:
        if len(num):
            print(heapq.heappop(num))
        else:
            print(0)
    else:
        heapq.heappush(num,n)