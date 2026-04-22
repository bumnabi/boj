def gen_prime_number(n,m):
    m=min(1000*10000,m)
    array = [True for i in range(m+1)] 
    for i in range(2, int(m**0.5) + 1):
        if array[i] == True: 
            for j in range(2*i,m+1,i):
                array[j] = False
    
    for i in range(m+1):
        if array[i] and n<=i<=m:
            if str(i) == str(i)[::-1]:
                print(i)
    print(-1)

n,m=map(int,input().split())
gen_prime_number(n,m)