import sys
from bisect import bisect_left as bl

input=sys.stdin.readline
M,N,L=map(int,input().split())
gun=list(map(int,input().split()))
gun.sort()

ans=0
for _ in range(N):
    x,y=map(int,input().split())

    idx=bl(gun,x)
    left=right=10**12
    if idx != M: right=abs(x-gun[idx])+y
    if idx!=0: left=abs(x-gun[idx-1])+y

    if min(left,right) <= L:
        ans+=1

print(ans)