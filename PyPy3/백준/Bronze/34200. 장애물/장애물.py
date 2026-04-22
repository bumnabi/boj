N=int(input())
l=list(map(int,input().split()))

p=ans=0
for i in l:
    if i==p: ans=-1; break
    n=(i-1)-p
    cnt=n//2 + int(n%2!=0) + 1
    ans+=cnt
    p=i+1

print(ans)