N=int(input())
l=[int(input()) for _ in range(N)]
a=l.pop(0)

l.sort(reverse=True)
ans=0
while l and a<=l[0]:
    l[0]-=1
    a+=1
    ans+=1
    l.sort(reverse=True)
print(ans)