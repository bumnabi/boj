l=[list(map(int,input().split())) for _ in range(3)]
yx=[]
yx.append([(0,0),(0,1),(0,2)])
yx.append([(1,0),(1,1),(1,2)])
yx.append([(2,0),(2,1),(2,2)])
yx.append([(0,0),(1,0),(2,0)])
yx.append([(0,1),(1,1),(2,1)])
yx.append([(0,2),(1,2),(2,2)])
yx.append([(0,0),(1,1),(2,2)])
yx.append([(0,2),(1,1),(2,0)])

def getsum():
    for series in yx:
        s,c=0,0
        for y,x in series:
            if l[y][x]!=0:
                c+=1
                s+=l[y][x]
        if c==3: return s
    return 0

def update(rs):
    for series in yx:
        s,c=0,0
        for y,x in series:
            if l[y][x]!=0:
                c+=1
                s+=l[y][x]
        if c==2 and rs-s!=0:
            for y,x in series:
                if l[y][x]==0:
                    l[y][x]=rs-s
                    return True
    return False 

def isbingo():
    result=set()
    for series in yx:
        s=0
        for y,x in series:
            s+=l[y][x]
        result.add(s)
    return len(result)==1

zero=[]
for y in range(3):
    for x in range(3):
        if l[y][x]==0:
            zero.append((y,x))

if zero:
    for i in range(1,20000):
        y,x=zero[0]
        l[y][x]=i
        s=getsum()
        while update(s): pass
        if isbingo():  break
        for y,x in zero:
            l[y][x]=0

for r in l: print(*r)