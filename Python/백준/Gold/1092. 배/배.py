n=int(input())
crane=list(map(int,input().split()))
crane.sort()

m=int(input())
box=list(map(int,input().split()))
box.sort()
remain_box=len(box)

bi=0
ans=0
for i in range(n):
    per_crane= remain_box//(n-i) + int(remain_box%(n-i)!=0)
    for j in range(per_crane):
        if crane[i]>=box[bi]:
            bi+=1
            remain_box-=1
        else:
            break
    ans=max(ans,j+1)

if bi!=m: ans=-1

print(ans)