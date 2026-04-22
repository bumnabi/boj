l=list(map(int,input().split()))
a=sorted(l)
d=sorted(l,reverse=True)

ans='mixed'
if l==a:
    ans='ascending'
elif l==d:
    ans='descending'
print(ans)