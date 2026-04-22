#2675 문자열 반복, 브론즈 2
n=int(input())

def make(m,s):
    ans=''
    for i in s:
        ans += i*m 
    return ans

for i in range(n):
    m,s = input().split()
    m=int(m)
    print(make(m,s))