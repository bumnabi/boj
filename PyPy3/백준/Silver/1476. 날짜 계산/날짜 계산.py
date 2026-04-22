def sol():
    e,s,m=1,1,1
    for year in range(1,10**10):

        if e==E and s==S and m==M:
            return year 
        
        e,s,m=e+1,s+1,m+1
        if e%16==0: e=1
        if s%29==0: s=1 
        if m%20==0: m=1
    return 0

E,S,M=map(int,input().split())
print(sol())