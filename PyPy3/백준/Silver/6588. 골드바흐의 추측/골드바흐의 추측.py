import sys 
input=sys.stdin.readline

#1000000까지의 prime number를 구한다
MAX=1000001
is_prime_num=[True]*MAX
is_prime_num[0]=False
is_prime_num[1]=False
def gen_pn():
    for i in range(2,MAX):
        if is_prime_num[i]:
            for j in range(i*2,MAX,i):
                is_prime_num[j]=False

gen_pn()
#0 아닐때까지의 입력값에 대한 검증
while True:
    n=int(input().strip())
    if not n: break 
    
    #3부터 홀수만 검사
    for i in range(3,MAX,2):
        if is_prime_num[i] and is_prime_num[n-i]:
            print(f'{n} = {i} + {n-i}')
            break 
    else:
        print("Goldbach's conjecture is wrong.")