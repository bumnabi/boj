N=int(input())

for i in range(1,N+1):
    l=' '*(N-i) + '* '*(i-1) + '*'
    print(l)