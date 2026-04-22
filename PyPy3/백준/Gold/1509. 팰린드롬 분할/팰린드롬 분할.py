import sys
sys.setrecursionlimit(2000)

def ispalindrome(s,l,r):
    while l<r:
        if s[l]!=s[r]: return False 
        l+=1
        r-=1
    return True

def solve(s,lo,ro):
    if len(s)==0: return 0
    if len(s)==1: return 1

    if dp[lo][ro]!=-1: return dp[lo][ro]
    rtn=10**12
    r=len(s)-1
    while r>=0:
        if ispalindrome(s,0,r):
            cnt=1+solve(s[r+1:],lo+r+1,ro)
            rtn=min(cnt,rtn)
        r-=1

    dp[lo][ro]=rtn
    return rtn

S=input()
dp=[[-1]*len(S) for _ in range(len(S))]
print(solve(S,0,len(S)-1))