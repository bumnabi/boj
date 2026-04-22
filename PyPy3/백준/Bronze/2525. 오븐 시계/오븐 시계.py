h,m=map(int,input().split())
time=int(input())

h2=time//60
m2=time%60

h+=h2 
m+=m2

if m>=60:
    m=m%60
    h+=1

if h>=24:
    h=h%24

print(h,m)