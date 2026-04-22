A=[str(i) for i in range(10)]+[chr(i) for i in range(65,91)]
n,m=map(int,input().split())
ans=''
while n:
    ans=A[n%m]+ans
    n=n//m
print(ans)