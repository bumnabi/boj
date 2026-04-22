def sol(w,y,x,v,ty,tx):
    if w==N:
        if v==1: return 1
        if y+offset <= ty < y+offset+K and x+offset <= tx < x+offset+K: return 1
        return 0

    w=w//N
    if v==1: return sol(w,y,x,1,ty,tx)
    for y1 in range(N):
        for x1 in range(N):
            nv = 1 if (offset<=y1<N-offset and offset<=x1<N-offset) else 0

            if y+y1*w <= ty < y+(y1+1)*w and x+x1*w <= tx < x+(x1+1)*w:
                return sol(w,y+y1*w,x+x1*w,nv,ty,tx)
    return 0

S,N,K,y1,y2,x1,x2=map(int,input().split())
offset=(N-K)//2
W=N**S
for y in range(y1,y2+1):
    for x in range(x1,x2+1):
        print(sol(W,0,0,0,y,x),end='')
    print()