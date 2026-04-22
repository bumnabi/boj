import sys
input=sys.stdin.readline
ans=0
for _ in range(int(input())):
    ans+=int(input())-1
print(ans+1)