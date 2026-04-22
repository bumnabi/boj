N=int(input())
A=0
for i in range(N,max(0,N-200),-1):
 t=i+sum(list(map(int,list(str(i)))))
 if t==N: A=i
print(A)