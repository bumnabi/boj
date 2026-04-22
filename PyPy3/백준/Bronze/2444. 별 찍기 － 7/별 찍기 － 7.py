N=int(input())
M=2*N-1

for i in range(1,M+1,2):
    print(f"{'*'*i:^{M}}".rstrip())
for i in range(M-2,0,-2):
    print(f"{'*'*i:^{M}}".rstrip())