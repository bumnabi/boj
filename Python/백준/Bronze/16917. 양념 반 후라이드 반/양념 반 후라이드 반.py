A,B,C,X,Y=map(int,input().split())

c1 = A*X + B*Y 
c2 = min(X,Y)*2*C + ((Y-X)*B if X < Y else (X-Y)*A)
c3 = max(X,Y)*2*C

print( min(c1,c2,c3) )