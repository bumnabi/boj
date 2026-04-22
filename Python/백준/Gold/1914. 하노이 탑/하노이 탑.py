import sys
P=sys.stdout.write
def hanoi(n,s,e,m):
    if n==0: return
    hanoi(n-1,s,m,e)
    P(f'{s} {e}\n')
    hanoi(n-1,m,e,s)

N=int(input())
P(f'{2**N-1}\n')
if N<=20: hanoi(N,1,3,2)