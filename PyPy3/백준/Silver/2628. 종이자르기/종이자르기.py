W,H=map(int,input().split())
N=int(input())

Y=[0,H]
X=[0,W]

for _ in range(N):
    a,v=map(int,input().split())
    if a: X.append(v)
    else: Y.append(v)

Y.sort()
X.sort()

answer=0
for y in range(1,len(Y)):
    for x in range(1,len(X)):
        area=( Y[y]-Y[y-1])*(X[x]-X[x-1])
        answer=max(area,answer)

if answer==0: area=W*H
print(answer)