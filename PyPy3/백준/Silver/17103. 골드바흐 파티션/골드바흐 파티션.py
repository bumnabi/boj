#아리토스테네스의 체로 Prime_nums를 구한다
MAX=1000001
prime_nums=[]
is_PN=[True]*MAX 
is_PN[0]=False
is_PN[1]=False

def get_pn():
    for i in range(2,MAX):
        if is_PN[i]:
            prime_nums.append(i)
            for j in range(2*i,MAX,i):
                is_PN[j]=False

#주어진 n을 만족하는 조합의 개수를 구한다. 
#중복 카운트를 예방하기위해 n의 절반까지만 검사한다
def check(n):
    ret=0
    for i in prime_nums:
        if i > (n//2): break 
        if is_PN[n-i]: ret+=1 
    return (ret)

#prime_nums 구한다. 
get_pn()

#입력에 대한 출력
for _ in range(int(input())):
    print( check(int(input()) ) )

