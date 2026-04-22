d={1:1,2:2,3:3}
for _ in range(int(input())):
    a,b=map(int,input().split())
    d[b],d[a]=d[a],d[b]

for i,v in d.items():
    if v==1:
        print(i)