n=int(input())
arr=list(map(int,input().split()))

ans=0
target=1 

for i in arr:
    if i==target:
        target+=1 
    else:
        ans+=1 
        continue

print(ans)