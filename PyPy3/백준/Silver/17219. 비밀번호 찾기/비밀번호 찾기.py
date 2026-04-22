n,m=map(int,input().split())

dic={}
for i in range(n):
    k,v=input().split()
    dic[k]=v 

for j in range(m):
    print(dic[input()])