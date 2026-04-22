from collections import deque
def mii():
    return map(int,input().split())

Q=deque()

N=int(input())
T=int(input())
hands=list(mii())
for h in hands:
    Q.append(h)

game=list(mii())
ans=[]
for g in game:
    for i in range( (g-1)%(N*2)):
        Q.append(Q.popleft())
    ans.append(Q[0])
print(*ans)