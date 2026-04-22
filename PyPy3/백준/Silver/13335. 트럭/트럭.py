from collections import deque

N,W,L=map(int,input().split())
l=list(map(int,input().split()))

Q=deque()

for i in range(W):
    Q.append(0)

current_w=0
ans=0
for i in l:
    while current_w+i>L:
        current_w-=Q.popleft()
        if current_w+i>L:
            Q.append(0)
        ans+=1
    Q.append(i)
    current_w+=i

    if len(Q)>W:
        current_w-=Q.popleft()
        ans+=1        
while Q:
    Q.popleft()
    ans+=1

print(ans)