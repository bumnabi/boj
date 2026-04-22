n, h = map(int,input().split())
arr=list(map(int,input().split()))

ans=-1
hp=0
cnt=0
for i in arr:
    hp+=i 
    cnt+=1

    if hp>=h:
        ans=cnt
        break 

print(ans)