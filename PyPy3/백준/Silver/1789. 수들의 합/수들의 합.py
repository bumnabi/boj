
N=int(input())
t=0
for i in range(1,100000):
    t+=i
    if t==N:
        print(i)
        break
    elif t>N:
        print(i-1)
        break