day=int(input()) % 10 
arr=list(map(int,input().split()))

ans=0
for i in arr:
    if i%10 == day:
        ans+=1

print(ans)