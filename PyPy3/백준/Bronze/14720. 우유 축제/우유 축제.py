#14720 우유 축제,브론즈 2 
n=int(input())
milks = list(map(int,input().split()))

sequence = [0,1,2]
ans=0
for i in milks:
    if i==sequence[ans%3]:
        ans+=1

print(ans)