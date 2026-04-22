N = int(input())
A = list(map(int, input().split()))

for i in range(N - 2, -1, -1):
    A[i] = min(A[i], A[i+1])
print(sum(A))