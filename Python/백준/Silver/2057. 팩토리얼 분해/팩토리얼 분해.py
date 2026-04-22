#2057 팩토리얼 분해,실버5

#factorial 구하기
fac = [1]
for i in range(1,20):
    fac.append(fac[-1]*i)

#n보다 작은 factorial 값을 계속 빼준다.
n=int(input())
if n==0:
    n=-1

for i in fac[::-1]:
    if i <= n:
        n-=i 

if n==0:
    print('YES')
else:
    print('NO')

