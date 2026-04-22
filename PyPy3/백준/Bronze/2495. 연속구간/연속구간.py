for _ in range(3):
    cnt=1
    ans=0 

    s=input()
    prev=''
    for j in s:
        if j!=prev:
            ans=max(ans,cnt)
            cnt=1 
        else:
            cnt+=1
        prev=j 
    ans=max(ans,cnt)
    print(ans)