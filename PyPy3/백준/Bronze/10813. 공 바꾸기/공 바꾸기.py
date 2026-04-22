#10813 공 바꾸기 
n,m = map(int,input().split())

l = [i for i in range(n+1)]

for i in range(m):
    x,y = map(int,input().split())
    l[x],l[y] = l[y],l[x]

print(*l[1:])