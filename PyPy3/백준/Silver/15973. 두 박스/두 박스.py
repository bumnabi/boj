x,y,x2,y2=map(int,input().split())
p,q,p2,q2=map(int,input().split())
if p2<x or q2<y or p>x2 or q>y2:
    ans='NULL'
elif x==p2 and y==q2 or p==x2 and q==y2 or p==x2 and y==q2 or x==p2 and q==y2:
    ans='POINT' 
elif y==q2 or p==x2 or q==y2 or x==p2:
    ans='LINE'
else:
    ans='FACE'
print(ans)