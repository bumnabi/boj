#소수인지 판정
def is_prime(n):
    if n<2: return False
    for i in range(2,int(n**0.5)+1):
        if n%i==0: return False 
    return True

#소수 리스트 생성
def gen_pnlist():
    for i in range(2,100001):
        if is_prime(i):
            pn[i]=True
            pn_list.append(i)

#소인수 분해하고 길이를 return 
def prime_factorization(n):
    rtn = []
    i=0
    while n>1:
        if n % pn_list[i] == 0:
            rtn.append(pn_list[i])
            n //= pn_list[i]
        else:
            i+=1
    return len(rtn)

#input & init global
ans=0
pn=[False]*100001
pn_list=[]
N,M=map(int,input().split())

#gen prim number
gen_pnlist()
for i in range(N,M+1):
    if not pn[i]:
        a=prime_factorization(i)
        if pn[a]:
            ans+=1
#정답 출력
print(ans)