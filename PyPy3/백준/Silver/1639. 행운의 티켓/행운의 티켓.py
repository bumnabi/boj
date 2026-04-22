s=input()
N=len(s)
ans=0
for i in range(N):
    l,r=i,i+1 
    t_max=l_sum=r_sum=0
    t_len=1
    while 0<=l<N and 0<=r<N:
        l_sum+=int(s[l])
        r_sum+=int(s[r])

        if l_sum==r_sum: t_max=t_len
        t_len+=1
        l-=1
        r+=1
    
    ans=max(t_max,ans)

print(ans*2)