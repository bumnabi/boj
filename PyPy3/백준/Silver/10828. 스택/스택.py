import sys
x=sys.stdin.readline
n = int(x().strip())
s = []
for i in range(n):
    i = x().strip().split()
    c = i[0][:2]
    l = len(s)
    if c == 'pu':
        s.append(i[1])
    elif c == 'po':
        print( s.pop() if l else -1)
    elif c == 'si':
        print(l)
    elif c == 'em':
        print( 0 if l else 1)
    elif c == 'to':
        print( s[-1] if l else -1)