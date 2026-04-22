import itertools as it 

n,m=map(int,input().split())
arr=[i for i in range(1,n+1)]

for i in it.product(arr, repeat=m):
    print(*i)