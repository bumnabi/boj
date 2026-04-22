a=list(input())
a.sort(reverse=True)
n=int( "".join(a) )
print(n if n%30==0 else -1)