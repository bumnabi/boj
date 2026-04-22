#조카 M을 만족하는 가장큰 과자 길이를  binary search로 구한다.
#과자 길이의 범위는 1~max(arr)이다. 
def bs(l,r):
    ans=0
    while l<=r:
        mid=(l+r)//2
        
        #과자 길이가 mid 일때 만족하는 과자의 갯수를 구한다
        cnt=0
        for i in arr:
            cnt+=i//mid
        #과자가 조카보다 많으면 ans에 저장하고 더 큰 과자를 탐색해본다
        if cnt>=M:
            ans=max(ans,mid)
            l=mid+1
        #적으면 과자 길이를 더 줄인다
        else:
            r=mid-1
    return ans
    
M,N=map(int,input().split())
arr=list(map(int,input().split()))
print(bs(1,max(arr)))