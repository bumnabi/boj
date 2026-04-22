from collections import deque
import sys

input = sys.stdin.readline
N,L=map(int,input().split())
l=list(map(int,input().split()))

que=deque()
for i in range(N):
    while que and que[0][1]<i: que.popleft()
    while que and que[-1][0] >= l[i]: que.pop()
    que.append((l[i],i+L-1))
    print(que[0][0],end=' ')