N=int(input())
arr=[]

for _ in range(N):
    n,d,m,y=input().split()
    arr.append([int(y),int(m),int(d),n])
arr.sort()

print(arr[-1][3])
print(arr[0][3])