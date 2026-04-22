N=int(input())
for _ in range(N):
    s=input()
    W=int(input())
    az=[[] for _ in range(26)]
    for i,v in enumerate(s):
        az[ord(v)-97].append(i)

    long,short=0,10**6
    for i in range(26):
        if len(az[i])<W: continue
        window=az[i][W-1]-az[i][0]+1
        long=max(long,window)
        short=min(short,window)
        for j in range(W,len(az[i])):
            window=az[i][j]-az[i][j-W+1]+1
            long=max(long,window)
            short=min(short,window)
    if long==0:
        print(-1)
    else:
        print(short,long)