N=int(input())

l=2*N-1
for i in range(l,0,-2):
    print(f"{'*'*i:^{l}}".rstrip())
for i in range(3,l+1,2):
    print(f"{'*'*i:^{l}}".rstrip())