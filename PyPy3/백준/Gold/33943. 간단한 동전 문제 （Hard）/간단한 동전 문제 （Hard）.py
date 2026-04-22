from collections import deque
N,M = map(int,input().split())
if N==0: # N==0이고 M==0이면 정답은 0, 0원은 동전 0개로 가능 M!=0 이면 -1
    print(-1 if M else 0)  
    exit()

#나머지 정상적인 경우는 BFS로 풀수 있다. 
P =list(map(int,input().split()))

V=[float('inf')]*20001

V[0]=0
Q=deque()
Q.append(0)

while Q:
    pos=Q.popleft()

    for i in P:
        np=pos+i

        if -10000<=np<=10000 and V[np]>V[pos]+1:
            V[np]=V[pos]+1
            Q.append(np)

ans=V[M]
print( -1 if ans==float('inf') else ans)