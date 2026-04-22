import sys
input=sys.stdin.readline
print=sys.stdout.write
P=lambda x:print(f'{x}\n')
for _ in range(int(input())):
    a,b=map(int,input().split())
    ans=1
    for _ in range(b):
        ans*=a
        ans%=10
    P(ans if ans else 10)