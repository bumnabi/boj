n,m=map(int,input().split())

dic1={}
dic2={}
for i in range(n):
    pm=input()
    dic1[pm]=i+1 
    dic2[i+1]=pm

for j in range(m):
    pm=input()
    if pm.isdigit():
        print(dic2[int(pm)])
    else:
        print(dic1[pm])