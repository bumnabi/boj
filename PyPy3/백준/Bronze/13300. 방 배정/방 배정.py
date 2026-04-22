n,k=map(int,input().split())
arr=[[0,0] for _ in range(6)]
for _ in range(n):
    s,g=map(int,input().split())
    arr[g-1][s]+=1 

ans=0
for girl,boy in arr:
    ans+=boy//k
    ans+=girl//k
    if boy % k!=0:
        ans+=1
    if girl % k!=0:
        ans+=1

print(ans)