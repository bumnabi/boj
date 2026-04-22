from collections import deque
N,K=map(int,input().split())
S=[input() for _ in range(2)]
V=[[False]*N for _ in range(2)]

def bfs():
    Q=deque([(0,0,0)])# index,Pos,Sec

    while Q:
        idx,pos,sec=Q.popleft()
        for i,np in enumerate([pos-1,pos+1,pos+K]):
            if np>=N: 
                return 1
            if i==2: idx= 0 if idx==1 else 1
            if sec<np<N and not V[idx][np] and S[idx][np]=='1':
                Q.append((idx,np,sec+1))
                V[idx][np]=True

    return 0
print(bfs())