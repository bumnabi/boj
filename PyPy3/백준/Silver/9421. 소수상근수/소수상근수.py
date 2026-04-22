import math

def get_prime_number(n):
    array = [True for i in range(n+1)] 
    for i in range(2, int(math.sqrt(n) + 1)):
        if array[i] == True: 
            for j in range(2*i,n+1,i):
                array[j] = False
    return [i for i in range(2,n+1) if array[i]]

def is_sangun(n):
    check=[]
    while n!=1:
        if n < 10:
            n=n*n 
        else:
            t=0
            for i in str(n):
                t+=int(i)**2
            n=t 
        if n in check:
            return False 
        else:
            check.append(n)
    return True

#input
N=int(input())
pn=get_prime_number(N)

for i in pn:
    if is_sangun(i): 
        print(i)