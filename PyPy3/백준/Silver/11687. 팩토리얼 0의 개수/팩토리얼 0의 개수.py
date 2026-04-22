N=int(input())
def cnt5(n):
    rtn=0
    i=5
    while n>=i:
        rtn+=n//i
        i*=5
    return rtn

left,right=5,10**9
ans=-1
while left<=right:
    mid=(left+right)//2
    c=cnt5(mid)
    if N==c:
        ans=mid
        right=mid-1
    elif N<c:
        right=mid-1
    else:
        left=mid+1

print(ans)