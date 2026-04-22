def gen_pn():
    prime=[True]*100000
    prime[0],prime[1]=False,False

    for i in range(2,int(100000**0.5)+1):
        if prime[i]:
            for j in range(i*2,100000,i):
                prime[j]=False
    
    return [i for i in range(100000) if prime[i]]

primn=gen_pn()

def solve(a):
    ret = {}
    for i in primn:
        cnt=0
        while a%i==0:
            a=a//i
            cnt+=1
            ret[i]=cnt
        if a==0: break
    
    for k,v in ret.items():
        print(k,v)

N=int(input())
for _ in range(N):
    solve(int(input()))