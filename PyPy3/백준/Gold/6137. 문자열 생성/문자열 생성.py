import sys

def left_less_than(s,l,r):
    while s[l]==s[r] and l<r:
        l+=1
        r-=1
    return s[l] < s[r]

def sol(s):
    ans=''
    l,r=0,N-1
    while l<=r:
        if s[l] < s[r]:
            ans+=s[l]
            l+=1
        elif s[l] > s[r]:
            ans+=s[r]
            r-=1
        else:
            if left_less_than(s,l,r):
                ans+=s[l]
                l+=1
            else:
                ans+=s[r]
                r-=1
    
    cnt=N//80
    if N%80:
        cnt+=1

    for i in range(cnt):
        print(ans[i*80:(i+1)*80])

if __name__=='__main__':
    read=sys.stdin.readline
    N=int(input())
    s=''
    for _ in range(N):
        s+=input()
    sol(s)