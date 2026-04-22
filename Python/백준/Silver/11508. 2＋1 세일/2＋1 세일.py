n=int(input())
l=[int(input()) for _ in range(n)]
l.sort(reverse=True)

ans=0
for i in range(0,n,3):
    l3=l[i:i+3]
    ans += sum(l3)
    if len(l3)==3:
        ans-=min(l3)

print(ans)