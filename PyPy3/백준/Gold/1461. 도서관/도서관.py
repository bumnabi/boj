def walk_count(l):
    rtn=0
    for i in range(0,len(l),M):
        rtn+=max(l[i:i+M])*2
    return rtn

N,M=map(int,input().split())
M=min(N,M)

nums=list(map(int,input().split()))

ans=0
nums_m=[]
nums_p=[]

max_abs=0
max1=0
for i,v in enumerate(nums):
    if nums[i] < 0:
        nums_m.append(-v)
    else:
        nums_p.append(v)
    
    if max_abs < abs(v):
        max_abs = abs(v)
        max1=v

nums_m.sort(reverse=True)
nums_p.sort(reverse=True)

ans=0
if max1 > 0:
    max_part=nums_p
else:
    max_part=nums_m

for i in range(min(len(max_part),M)):
    max_part.pop(0)

ans+=max_abs
ans+=walk_count(nums_m)
ans+=walk_count(nums_p)

print(ans)