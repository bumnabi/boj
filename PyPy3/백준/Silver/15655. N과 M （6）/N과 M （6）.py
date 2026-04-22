import itertools as it 

n,m=map(int,input().split())
arr=sorted(list(map(int,input().split())))

for i in it.combinations(arr,m):
    print(*i)
