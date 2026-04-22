import sys
from bisect import bisect_left

def mii():
    return map(int,input().split())

input=sys.stdin.readline

N=int(input())
arr=list(mii())
arr.sort()

M=int(input())
query=list(mii())

for i in query:
    idx=bisect_left(arr,i)
    print( 1 if idx<N and arr[idx]==i else 0,end=' ')