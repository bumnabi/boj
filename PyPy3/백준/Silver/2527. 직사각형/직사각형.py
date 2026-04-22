for _ in range(4):
    x,y,p,q,x2,y2,p2,q2=list(map(int,input().split()))

    if p2<x or q2<y or p<x2 or q<y2:
        ans='d'
    elif x==p2 and y==q2 or p==x2 and q==y2 or p==x2 and y==q2 or x==p2 and q==y2:
        ans='c' 
    elif y==q2 or p==x2 or q==y2 or x==p2:
        ans='b'
    else:
        ans='a'
    print(ans)