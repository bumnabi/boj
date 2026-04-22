#7572 간지, 브론즈2
y=int(input())
t12 = chr((y+8)%12 + 65)
t10 = str((y+6)%10)

print( t12+t10 )