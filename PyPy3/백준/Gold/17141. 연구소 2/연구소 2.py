from collections import deque
from itertools import combinations as comb
def bfs(s):
    v=[[0]*N for _ in range(N)]
    que=deque()
    for i in s:
        y,x=n2[i]
        que.append((y,x,0))
        v[y][x]=1

    while que:
        y,x,d=que.popleft()

        for dy,dx in [(-1,0),(1,0),(0,-1),(0,1)]:
            ny,nx = y+dy,x+dx
            if 0<=ny<N and 0<=nx<N and l[ny][nx] in [0,2] and not v[ny][nx]:
                v[ny][nx]=1
                que.append((ny,nx,d+1))
    
    for y in range(N):
        for x in range(N):
            if ( l[y][x]==0 or l[y][x]==2 ) and v[y][x]==0:
                return -1

    return d

N,M=map(int,input().split())
l=[list(map(int,input().split())) for _ in range(N)]
n2=[]
for y in range(N):
    for x in range(N):
        if l[y][x]==2:
            n2.append((y,x))

nums=list(range(len(n2)))
rtn=set()
for p in comb(nums,M):
    rtn.add(bfs(p))
rtn=list(rtn)
rtn.sort()

if rtn[-1]==-1: 
    ans=-1
elif rtn[0]==-1:
    ans=rtn[1]
else:
    ans=rtn[0]
print(ans)