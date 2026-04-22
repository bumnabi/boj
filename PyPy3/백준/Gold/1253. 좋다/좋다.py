import sys
from bisect import bisect_left,bisect_right

input=sys.stdin.readline
N=int(input())
arr=list(map(int,input().split()))
arr.sort()

sum=set()
ans=0
for i in range(N):
    for j in range(i+1,N):
        s=arr[i]+arr[j]
        if s not in sum:
            l=bisect_left(arr,s)
            r=bisect_right(arr,s)
            if r-l>0 and i!=l and j!=l:
                ans+=(r-l)
                sum.add(s)

print(ans)