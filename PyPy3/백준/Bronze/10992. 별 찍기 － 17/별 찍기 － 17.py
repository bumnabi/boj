N=int(input())

for i in range(1,N):
    s=' '*(N-i)+'*'
    if i==1:
        print(s)
    else:
        center_space=' '*((i-1)*2-1)
        print(s+center_space+'*')

print('*'*(2*N-1))