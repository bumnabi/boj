import sys 
import heapq 
heap = []

input=sys.stdin.readline
n = int(input().strip())
for i in range(n):
    x = int(input().strip())
    if x == 0:
        if heap:
            a,b = heapq.heappop(heap)
            print(b)
        else:
            print(0)
    elif x < 0:
        heapq.heappush(heap,(-x,x))
    else:
        heapq.heappush(heap,(x,x))