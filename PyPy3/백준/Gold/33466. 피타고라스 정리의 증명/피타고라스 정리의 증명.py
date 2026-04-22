import sys
input=sys.stdin.readline
print=sys.stdout.write

def fn(n):
    ans=n
    ans+=(n//2)*2 

    print(f'{ans}\n')

for _ in range(int(input())):
    fn(int(input()))