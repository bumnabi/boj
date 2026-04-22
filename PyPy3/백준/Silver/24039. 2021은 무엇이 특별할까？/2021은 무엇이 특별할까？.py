from bisect import bisect_left as bl

def isprime(n):
    for i in range(2, int(n**0.5)+1):
        if n%i==0:
            return False
    return True 

pn=[]
for i in range(2,1000):
    if isprime(i):
        pn.append(i)

sn=[]
for i in range(1,len(pn)):
    sn.append(pn[i-1]*pn[i])
sn.sort()

n=int(input())
idx=bl(sn,n)
if sn[idx]==n:
    idx+=1
print(sn[idx])