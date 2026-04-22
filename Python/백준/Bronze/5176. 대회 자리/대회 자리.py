for _ in range(int(input())):
    p,m=map(int,input().split())
    l=[0]*(m+1)
    ans=0
    for _ in range(p):
        a=int(input())
        if l[a]==0:
            l[a]=a
        else:
            ans+=1
    print(ans)