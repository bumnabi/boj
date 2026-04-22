a = [1,0]
b = [0,1]

n = int(input())

for i in range(2,n+1):
    a.append(a[-1]+a[-2])
    b.append(b[-1]+b[-2])

print(a[n],b[n])