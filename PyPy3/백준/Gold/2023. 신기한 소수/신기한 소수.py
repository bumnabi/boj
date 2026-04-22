def isprime(n):
    if n<2: return False
    for i in range(2,int(n**0.5)+1):
        if n%i==0: return False
    return True

def makepn(n,s):
    if n==N:
        if isprime(int(s)):
            print(s)
        return
    
    for i in range(10):
        s2=s+str(i)
        if isprime(int(s2)):
            makepn(n+1,s2)
N=int(input())
makepn(0,'')