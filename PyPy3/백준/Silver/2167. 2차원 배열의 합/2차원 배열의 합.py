H,W=map(int,input().split())
arr=[ list(map(int,input().split())) for _ in range(H)]

accu_sum=[[0]*W for _ in range(H)]
for y in range(H):
    for x in range(W):
        accu_sum[y][x]=arr[y][x]
        if x!=0:
            accu_sum[y][x]+=accu_sum[y][x-1]

for _ in range(int(input())):
    y1,x1,y2,x2=map(int,input().split())
    y1,x1,y2,x2=y1-1,x1-1,y2-1,x2-1
    ans=0
    for y in range(y1,y2+1):
        ans+=accu_sum[y][x2]
        if x1!=0: 
            ans-=accu_sum[y][x1-1]
    print(ans)