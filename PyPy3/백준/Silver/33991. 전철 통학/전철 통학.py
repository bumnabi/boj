def fn(dist,gap):
    mok=dist//gap
    if dist%gap==0:
        return mok*gap
    else:
        return (mok+1)*gap

x1,y1,x2,y2,x3,y3=map(int,input().split())
station=[(x1,y1),(x2,y2),(x3,y3)]

N=int(input())

for i in range(N):
    sx,sy,a,b,c=map(int,input().split())
    
    ans=10**12
    for (x,y),interval in zip(station,[a,b,c]):
        dist = abs(sx-x)+abs(sy-y)
        rtn=fn(dist,interval)
        ans=min(ans,rtn)
    
    print(ans)