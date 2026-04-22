#리스트를 집합으로 변경한 버젼
iin = lambda : (int(input()),list(map(int,input().split())))
N,choo= iin()
M,bead= iin()

weights=set([0])

for w in choo:
    new_w=set()
    for i in weights:
        new_w.add(i-w)
        new_w.add(i+w)
    weights.update(new_w)

for i in  bead:
    print( 'Y' if i in weights else 'N',end=' ')