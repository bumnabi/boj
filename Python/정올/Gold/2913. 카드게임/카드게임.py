from collections import deque
import sys
sys.setrecursionlimit(5000)

def dfs(l,r):
    global ans
    if l>=N or r>= N:
        return 0
    if memo[l][r]!=-1:
        return memo[l][r]

    if L[l]>R[r]:
        rtn = dfs(l,r+1) + R[r]
    else:
        rtn = max(dfs(l+1,r), dfs(l+1,r+1) )

    memo[l][r]=rtn
    return rtn

N=int(input())

L=list(map(int,input().split()))
R=list(map(int,input().split()))

memo = [[-1] * N for _ in range(N)]
# print(LQ,RQ)


print(dfs(0,0))