def fn_pn(m,n):
    if m<=1: m=2 
    for i in range(m,n+1):
        for j in range(2,int(i**0.5)+1):
            if i%j==0: break 
        else:
            prime_num.append(i)

prime_num=[]
m=int(input())
n=int(input())

fn_pn(m,n)
if len(prime_num)==0:
    print(-1)
else:
    print(sum(prime_num))
    print(min(prime_num))