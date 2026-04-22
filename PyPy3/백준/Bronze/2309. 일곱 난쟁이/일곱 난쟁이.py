import itertools as it 

arr=[int(input()) for _ in range(9)]
for i in it.combinations(arr,7):
    if sum(i)==100:
        j=sorted(list(i))
        print(*j,sep='\n')
        break 