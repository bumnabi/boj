N=int(input())
A=[int(input()) for _ in range(N)]
A.sort()
D=[0]*N
D[0]=A[0]
for i in range(1,N):
    D[i]=max(D[i-1]+A[i],D[i-2]+A[i-1]*A[i])
print(D[-1])