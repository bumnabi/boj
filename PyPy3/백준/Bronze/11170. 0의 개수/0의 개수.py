#11170 0의 개수, 브론즈1
t=int(input())

for i in range(t):
    n,m = map(int,input().split())
    count=0
    for j in range(n,m+1):
        count+=str(j).count('0')
    print(count)