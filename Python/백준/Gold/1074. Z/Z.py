n,r,c=map(int,input().split())
n=2**n

def fn(n,r,c):
    if n==1: return 0
    half=n//2
    if r<half and c<half: #1사 분면
        ans = fn(half,r,c)
    elif r<half and c>=half: #2사 분면
        ans = half*half + fn(half,r,c-half)
    elif r>=half and c<half: #3사 분면
        ans = half*half*2+fn(half,r-half,c)
    elif r>=half and c>=half: #4사 분면
        ans = half*half*3 + fn(half,r-half,c-half)
    return ans

print(fn(n,r,c))