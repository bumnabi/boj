#2805 나무자르기,실버2
DEBUG=False 


def b_search1(left,right):
    global n,m
    ans=-1
    while left<=right:
        mid = (left+right)//2 

        get=s[mid]-arr[mid]*(n-mid)
        if get==m:
            return (True,mid)
        elif get < m:
            right=mid-1
        else:
            if DEBUG: print('bingo 111',mid)
            ans=mid
            left=mid+1

    return (False,ans)

def b_search2(left,right,idx):
    global n,m
    if DEBUG: print('b_search2',left,right,idx)
    ans=0
    while left<=right:
        mid = (left+right)//2 

        get=s[idx]-mid*(n-idx)
        if get==m:
            return mid
        elif get < m:
            right=mid-1
        else:
            if DEBUG: print('bingo 222',mid,left,right,get,m,right-left)
            ans=mid
            left=mid+1 

    return ans

n,m=map(int,input().split())
arr=list(map(int,input().split()))

s=[0]*n
arr.sort()

s[-1]=arr[-1]
for i in range(n-2,-1,-1):
    s[i]=arr[i]+s[i+1]

bingo,idx=b_search1(0,n-1)

if DEBUG: print(arr)
if DEBUG: print(s)
if DEBUG: print('b_search1 ',bingo,idx)

if bingo:
    print(arr[idx]) 
else:
    if idx==-1:
        idx=b_search2(0,arr[0],0)
    elif idx == n-1:
        idx = b_search2(0,arr[idx],idx)
    else:
        idx = b_search2(arr[idx],arr[idx+1],idx+1)
    print(idx)