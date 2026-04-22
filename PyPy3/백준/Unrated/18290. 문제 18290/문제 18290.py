def mii():
    return map(int,input().split())

def comb(s,idx,k,used):
    global ans
    if k==0:
        ans=max(ans,s)
        return 

    for i,(y,x,v) in enumerate(l2[idx:]):
        for uy,ux,uv in used:
            if ux-1<=x<=ux+1 and y==uy or uy-1<=y<=uy+1 and x==ux:
                break
        else:
            used.append((y,x,v))
            comb(s+v,idx+i+1,k-1,used)
            used.pop()

ans=-10**10
H,W,K=mii()
l1=[list(mii()) for _ in range(H)]
l2=[]
for y in range(H):
    for x in range(W):
        l2.append( (y,x,l1[y][x]) )

comb(0,0,K,[])
print(ans)