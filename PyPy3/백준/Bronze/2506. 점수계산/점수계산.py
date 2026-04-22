n=int(input())
arr=list(map(int,input().split()))

ans=0
point=0
for i in arr:
    if i==0:
        point=0 
    else:
        point+=1 
    ans+=point 

print(ans)