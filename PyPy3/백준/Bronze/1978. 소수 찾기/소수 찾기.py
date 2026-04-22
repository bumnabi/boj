import math 

prime_nums=[]
def gen_pn():
    for i in range(2,1001):
        for n in range(2,int(i**0.5)+1):
            if i%n==0:
                break
        else:
            prime_nums.append(i)
gen_pn()

a=int(input())
nums=list(map(int,input().split()))
ans=0
for i in nums:
    if i in prime_nums:
        ans+=1
print(ans)