import itertools as it 

n,m=map(int,input().split())
arr=sorted(list(map(int,input().split())))

ans=set()
for i in it.combinations_with_replacement(arr,m):
    v=''
    for j in i:
        v+= f'{j} '
    ans.add(v.strip())

for i in ans:
    print(i)