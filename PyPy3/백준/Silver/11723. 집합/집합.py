import sys 

n=int(input())

s=set()
for i in range(n):
    cmd=sys.stdin.readline().strip().split()
    c0=cmd[0]
    if len(cmd) == 2:
        c1=int(cmd[1])

    if c0=='add':
        s.add(c1) 
    elif c0=='remove':
        if c1 in s:
            s.remove(c1)
    elif c0=='check':
        print(1 if c1 in s else 0)
    elif c0=='toggle':
        if c1 in s:
            s.remove(c1)
        else:
            s.add(c1)
    elif c0=='all':
        s = {i for i in range(1,21)}
    elif c0=='empty':
        s.clear()