from itertools import combinations_with_replacement as cwr 

v=[1,5,10,50]
ans=set()

for i in cwr(v,int(input())):
    ans.add(sum(i))

print(len(ans))