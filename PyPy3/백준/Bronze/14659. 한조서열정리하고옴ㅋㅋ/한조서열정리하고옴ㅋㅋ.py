N=int(input())
l=list(map(int,input().split()))

H=l[0]
ans=0
cnt=0
for i in l[1:]:
    if H<=i:
        H=i
        ans=max(ans,cnt)
        cnt=0
    else:
        cnt+=1
ans=max(ans,cnt)
print(ans)