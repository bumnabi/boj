import sys
from heapq import heappop as hpop, heappush as hpush

h=[]
N=int(input())
for i in range(N):
    hpush(h,int(sys.stdin.readline().strip()))

ans=0
while len(h) > 1:
    a,b=hpop(h),hpop(h)
    ans += (a+b)
    hpush(h, a+b)
print(ans)