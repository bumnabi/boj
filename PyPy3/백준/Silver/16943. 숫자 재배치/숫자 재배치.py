from itertools import permutations

A,B = input().split()
N=len(A)
A=list(A)
B=int(B)
A.sort(reverse=True)
for i in permutations(A,len(A)):
    if i[0]=='0': continue
    a=int(''.join(i))
    if a < B:
        print(a)
        break 
else:
    print(-1)