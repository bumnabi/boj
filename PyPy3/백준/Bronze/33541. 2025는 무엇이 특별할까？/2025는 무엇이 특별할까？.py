n=int(input())
for i in range(n+1,10000):
    a=str(i)
    a=(int(a[:2])+int(a[2:]))**2
    if a==i:
        print(i)
        break
else:
    print(-1)