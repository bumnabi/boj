import itertools as it 

n,m=map(int,input().split())
arr=sorted(list(map(int,input().split())))

for i in it.permutations(arr, m):
    print(*i)