min1=1000000
sum1=0

for _ in range(7):
    n=int(input())
    if n%2==1:
        sum1+=n 
        min1=min(n,min1)

if min1==1000000:
    print(-1)
else:
    print(sum1)
    print(min1)