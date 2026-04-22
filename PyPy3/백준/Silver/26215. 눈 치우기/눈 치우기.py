N=int(input())
l=list(map(int,input().split()))

ans=0
while len(l)>=2:
    l.sort()
    a=l.pop()
    b=l.pop()
    ans+=b
    l.append(a-b)

if l:
    ans+=l[0]

print(ans if ans<=1440 else -1)