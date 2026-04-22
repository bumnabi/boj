#1764 듣보잡,실버4
DEBUG=True 

n,m=map(int,input().split())

a=set()
b=set()

for i in range(n):
    a.add(input())

for i in range(m):
    b.add(input())

ans=list(a&b)
ans.sort()

print(len(ans))
for i in ans:
    print(i)