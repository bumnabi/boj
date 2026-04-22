#1904 01타일, 실버 3
a=1
b=2
c=a+b
n = int(input())
if n<=2:
    print(n)
else:
    for i in range(3,n+1):
        c = a + b 
        a,b = b,c%15746

    print(c%15746)