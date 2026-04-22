from bisect import bisect_left as bl
N,A,P=map(int,input().split())
if N==0:
    ans=1
else:
    l=list(map(int,input().split()))

    if l[0]<=A:
        ans=0
    
    if l[-1]==A and len(l)==P:
        ans=-1
    elif l[-1]>A:
        if len(l)<P:
            ans=len(l)+1
        else:
            ans=-1
    else:
        for i,v in enumerate(l):
            if v==A:
                ans=i+1
                break
            elif v<A:
                if i<P:
                    ans=i+1
                else:
                    ans=-1
                break

print(ans)