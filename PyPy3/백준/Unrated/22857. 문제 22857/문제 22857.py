N,K=map(int,input().split())
arr=list(map(int,input().split()))

l=r=0
t_len=0
cnt_K=0
ans=0
while r<N:
    if cnt_K<=K:
        if arr[r]%2==0:
            t_len+=1
        else:
            cnt_K+=1
        r+=1
    else:
        if arr[l]%2==0:
            t_len-=1
        elif cnt_K>0:
            cnt_K-=1
        l+=1
    ans=max(t_len,ans)
print(ans)