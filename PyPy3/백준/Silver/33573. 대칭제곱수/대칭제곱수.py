import sys 
input=sys.stdin.readline
print=sys.stdout.write

def check(n):
    x=int(n)**0.5
    return int(x)==x

for i in range(int(input())):
    s=input()
    print( 'YES\n' if check(s) and check(s[::-1]) else 'NO\n')