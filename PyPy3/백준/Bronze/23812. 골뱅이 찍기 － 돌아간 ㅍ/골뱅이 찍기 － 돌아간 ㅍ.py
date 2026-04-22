def A():
    for _ in range(N):
        print('@'*N+' '*N*3+'@'*N)

def B():
    for _ in range(N):
        print('@'*N*5)

N=int(input())

A()
B()
A()
B()
A()