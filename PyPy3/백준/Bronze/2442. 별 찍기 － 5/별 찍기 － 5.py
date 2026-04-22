N=int(input())
W=2*N-1

for i in range(1,W+1,2):
    print(f"{'*'*i:^{W}}".rstrip())