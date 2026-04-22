T=int(input())
l=r=1
sum=ans=0
while r<=(T+1):
    if sum==T:
        ans+=1

    if sum<=T:
        sum+=r
        r+=1
    else:
        sum-=l
        l+=1
    
print(ans)