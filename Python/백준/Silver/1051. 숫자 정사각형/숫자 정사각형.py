h,w=map(int,input().split())
l=[input() for _ in range(h)]

ans=0
for y in range(h):
    for x in range(w):
        for k in range(1,min(h-y,w-x)):
            if l[y][x]==l[y][x+k]==l[y+k][x]==l[y+k][x+k]:
                ans=max(ans,k)

print((ans+1)**2)