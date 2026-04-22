H,W=map(int,input().split())
l=[[0]*W for _ in range(H)]

for y in range(H):
    s=input()
    for x,v in enumerate(s):
        if v=='O':
            l[y][x]=1
n=0
ans=[]
for x in range(W):
    for y in range(H):
        n+=1
        if l[y][x]: continue
        if H==1 and x+1<W and l[y][x]+l[y][x+1]==0:
            l[y][x],l[y][x+1]=1,1
            ans.append((2,n,n+1))
        elif y+1<H and l[y][x]+l[y+1][x]==0:
            l[y][x],l[y+1][x]=1,1
            ans.append((2,n,n+1))
        else:
            l[y][x]=1
            ans.append((1,n))

print(len(ans))
for r in ans:
    print(*r)