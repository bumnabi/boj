N=int(input())
arr=list(map(int,input().split()))
arr.sort()

min=1e10
ans=()

for i in range(N):
  l,r=i+1,N-1
  while l<r:
    t=arr[i]+arr[l]+arr[r]

    if min>abs(t):
      min=abs(t)
      ans=(arr[i],arr[l],arr[r])
    
    if t>0:
        r-=1
    else:
        l+=1

print(*ans)