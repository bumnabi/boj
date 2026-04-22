N=int(input())

l=list(range(1,N+1))
ans=[]
while l:
    ans.append(l.pop(0))
    if l: l.append(l.pop(0))
print(*ans)