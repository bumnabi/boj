n=int(input())
dish=int(input())

arr=[tuple(map(int,input().split())) for _ in range(n)]
arr.sort(reverse=True)

ans=0
for v,area in arr:
    if dish-area>=0:
        dish-=area
        ans+=area*v
    else:
        ans+=dish*v
        break 

print(ans)