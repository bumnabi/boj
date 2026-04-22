N=int(input())
switch=list(map(int,input().split()))

for _ in range(int(input())):
    s,a=map(int,input().split())
    idx=a-1
    size=a
    if s==1:
        for i in range(idx,N,size):
            switch[i]=not switch[i]
    else:
        l,r=idx-1,idx+1
        switch[idx]=not switch[idx]
        while 0<=l<N and 0<=r<N and switch[l]==switch[r]:
            switch[l]=not switch[l]
            switch[r]=not switch[r]
            l-=1
            r+=1

for i in range(0,N,20):
    for v in switch[i:i+20]:
        print(1 if v else 0,end=' ')
    print()