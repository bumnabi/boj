from collections import deque
from itertools import combinations as comb
def bfs(s,inactive):
    v=[[-1]*N for _ in range(N)]
    rtn=0
    que=deque()
    for i in s:
        y,x=n2[i]
        que.append((y,x,0))
        v[y][x]=0
    
    for i in inactive:
        y,x=n2[i]
        l[y][x]=3

    while que:
        y,x,d=que.popleft()
        if l[y][x]==0:
            rtn=max(rtn,d)

        for dy,dx in [(-1,0),(1,0),(0,-1),(0,1)]:
            ny,nx = y+dy,x+dx
            if 0<=ny<N and 0<=nx<N and v[ny][nx]==-1 and l[ny][nx]!=1:
                v[ny][nx]=d+1
                que.append((ny,nx,d+1))
    
    for i in inactive:
        y,x = n2[i]
        l[y][x]=2
        v[y][x]=0

    for y in range(N):
        for x in range(N):
            if l[y][x] in [0,2] and v[y][x]==-1:
                return -1
    return rtn

N,M=map(int,input().split())
l=[list(map(int,input().split())) for _ in range(N)]
n2=[]
for y in range(N):
    for x in range(N):
        if l[y][x]==2:
            n2.append((y,x))

nums=list(range(len(n2)))
set_nums=set(nums)
rtn=set()
for p in comb(nums,M):

    inactive_v=set_nums-set(p)
    rtn.add(bfs(p,inactive_v))

rtn=list(rtn)
rtn.sort()

if rtn[-1]==-1: 
    ans=-1
elif rtn[0]==-1:
    ans=rtn[1]
else:
    ans=rtn[0]
print(ans)