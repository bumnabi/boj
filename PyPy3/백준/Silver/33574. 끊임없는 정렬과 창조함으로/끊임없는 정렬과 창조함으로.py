N=int(input())
ans=[]
for _ in range(N):
    l=list(map(int,input().split()))
    if l[0]==1:
        if l[1]==1:
            ans.sort()
        else:
            ans.sort(reverse=True)
    else:
        ans.insert(l[1],l[2])

print(len(ans))
print(*ans)