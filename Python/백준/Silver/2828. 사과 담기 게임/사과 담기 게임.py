N,M=map(int,input().split())
J=int(input())

l,r=1,M
ans=0
for _ in range(J):
    a=int(input())

    if a<l:
        ans+=l-a
        r-=l-a
        l=a
    elif a>r:
        ans+=a-r
        l+=a-r
        r=a
print(ans)