n=int(input())
s1=n-1
s2=1
s=''
for i in range(1,n+1):
    s=' '*s1+'*'
    s1-=1
    if i>=2: 
        s+= ' '*s2 + '*'
        s2+=2
    print(s)