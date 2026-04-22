mii=lambda:map(int,input().split())
N,M=mii()
l=list(mii())
print( 'DIMI' if sum(l)-N >= M else 'OUT' )