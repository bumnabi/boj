def a_to_dec(a,nums):
    ret=0
    for i,v in enumerate(nums):
        ret+=v*a**(n-i-1)
    return ret

def dec_to_b(b,dec):
    ret=[]
    while dec:
        ret.insert(0,dec%b)
        dec//=b
    print(*ret)

a,b=map(int,input().split())
n=int(input())
nums=list(map(int,input().split()))

dec=a_to_dec(a,nums)
dec_to_b(b,dec)