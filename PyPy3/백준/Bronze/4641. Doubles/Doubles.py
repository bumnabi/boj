while True:
    l=list(map(int,input().split()))

    if l[0]==-1: break
    l.sort()
    ans=0
    for i in range(1,len(l)):
        for j in range(i+1,len(l)):
            if l[i]*2==l[j]: ans+=1
    print(ans)