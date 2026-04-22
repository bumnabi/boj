from collections import deque

def bfs(start):
    MAX=100011
    visited=[MAX]*(MAX+1)
    min_time=MAX
    visited[start]=0
    cnt=0

    Q=deque()
    Q.append((start,0))
    while Q:
        pos,t=Q.popleft()
        if t>min_time: continue
        if pos==K:
            if min_time > t:
                min_time=t
                cnt=1 
            elif min_time==t:
                cnt+=1
            continue

        for i in [pos-1,pos+1,pos*2]:
            if 0<= i <=MAX and visited[i]>=(t+1):
                if i!=K: visited[i]=t+1
                Q.append((i,t+1))

    print(min_time)
    print(cnt)

N,K=map(int,input().split())
bfs(N)