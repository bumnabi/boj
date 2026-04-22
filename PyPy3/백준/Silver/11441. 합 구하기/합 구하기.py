import sys
input=sys.stdin.readline
print=lambda x:sys.stdout.write(str(x)+'\n')
n = int(input())
l=list(map(int,input().split()))
psum=[0]*(n+1)
for i in range(n):
    psum[i+1]=psum[i]+l[i]
m = int(input())
for _ in range(m):
    a,b=map(int,input().split())
    print(psum[b]-psum[a-1])