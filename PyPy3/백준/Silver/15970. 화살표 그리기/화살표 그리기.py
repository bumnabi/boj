N=int(input())
dot=[[] for i in range(N+1)]

for _ in range(N):
    x,y=map(int,input().split())
    dot[y].append(x)

ans=0
for xs in dot:
    if len(xs)<=1: continue
    xs.sort()
    for i in range(len(xs)):
        if i==0:
            ans+=abs(xs[i]-xs[i+1])
        elif i==(len(xs)-1):
            ans+=abs(xs[i]-xs[i-1])
        else:
            ans+=min(abs(xs[i]-xs[i+1]),xs[i]-xs[i-1])

print(ans)