I=lambda:list(map(int,input().split()))
A,B=I(),I()
S1,S2=0,0
for a,b,c in zip(A,B,[6,3,2,1,2]):
    S1+=a*c
    S2+=b*c
print(S1,S2)