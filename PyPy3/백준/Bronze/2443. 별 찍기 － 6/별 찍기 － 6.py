N=int(input())
M=2*N-1
for i in range(M,0,-2):
    print(f"{'*'*i:^{M}}".rstrip())