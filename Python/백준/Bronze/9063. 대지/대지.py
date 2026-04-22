gap=lambda a: max(a)-min(a)
N=int(input())
x,y=[],[]
for _ in range(N):
    a,b=map(int,input().split())
    x.append(a)
    y.append(b)
print(gap(x)*gap(y))