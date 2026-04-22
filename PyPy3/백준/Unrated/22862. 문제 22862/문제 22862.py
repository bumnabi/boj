N,K=map(int,input().split())
arr=list(map(int,input().split()))

l=r=0
even_cnt=0
odd_cnt=0
ans=0
while r<N:
    if odd_cnt<=K:
        if arr[r]%2==0:
            even_cnt+=1
        else:
            odd_cnt+=1
        r+=1
    else:
        if arr[l]%2==0:
            even_cnt-=1
        elif odd_cnt>0:
            odd_cnt-=1
        l+=1
    ans=max(even_cnt,ans)
print(ans)