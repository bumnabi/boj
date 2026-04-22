import sys
from heapq import heappop,heappush

# input
input = sys.stdin.readline
N = int(input())
nums=[]

for i in range(N):
    a=int(input())
    if a:
        heappush(nums,-a)
    else:
        print(-heappop(nums) if nums else 0)