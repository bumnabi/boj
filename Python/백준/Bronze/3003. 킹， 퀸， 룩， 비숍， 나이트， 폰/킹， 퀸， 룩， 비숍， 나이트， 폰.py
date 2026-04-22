correct=[1,1,2,2,2,8]
ans=[0]*6
a=list(map(int,input().split()))
for i in range(6):
    ans[i]=correct[i]-a[i]
print(*ans)