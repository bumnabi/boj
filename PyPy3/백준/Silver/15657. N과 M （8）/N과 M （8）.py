import itertools as it 

n,m=map(int,input().split())
arr=sorted(list(map(int,input().split())))

for i in it.combinations_with_replacement(arr,m):
    print(*i)
