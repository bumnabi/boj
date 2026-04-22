import sys

def solve():
    sum2=set()
    for i in range(N):
        for j in range(N):
            sum2.add(arr[i]+arr[j])

    for i in range(N-1,-1,-1):
        for j in range(i):
            if arr[i]-arr[j] in sum2:
                return arr[i] 

input=sys.stdin.readline
N=int(input())
arr=[int(input()) for _ in range(N)]
arr.sort()

print(solve())