N,T=map(int,input().split());l,A=0,-1
for i in range(1,N+1):
 s=str(i);l+=len(s)
 if l>=T:A=s[-(l-T)-1];break
print(A)