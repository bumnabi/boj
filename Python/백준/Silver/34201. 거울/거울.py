N,S=map(int,input().split())
mirror=list(map(int,input().split()))
l=list(range(N))
if N%2==0:
    p,gap=[],N//2
else:
    p,gap=[N//2],N//2+1

for i in range(N//2):
    p.append(i)
    p.append(i+gap)

for i in p:
    dist=abs(mirror[i]-S)
    if mirror[i]<S:
        S=mirror[i]-dist
    else:
        S=mirror[i]+dist
print(S)