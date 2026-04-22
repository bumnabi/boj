N=int(input())
s=input()

cnt={}
l=r=0
ans=0
while r<len(s):
    A=s[r]
    if A in cnt:
        cnt[A]+=1
    else:
        cnt[A]=1

    while len(cnt)>N:
        D=s[l]
        cnt[D]-=1
        if cnt[D]==0:
            del cnt[D]
        l+=1
    ans=max(ans,r-l+1)
    r+=1
print(ans)