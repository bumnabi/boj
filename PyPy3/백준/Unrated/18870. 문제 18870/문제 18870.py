import sys
from bisect import bisect_left

def mii():
    return map(int,input().split())

input=sys.stdin.readline

N=int(input())
arr=list(mii())

arr2=list(set(arr.copy()))
arr2.sort()

for i in arr:
    print(bisect_left(arr2,i),end=' ')