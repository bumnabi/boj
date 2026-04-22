def solve(w,y,x):
    if w==1:
        result[y][x]='*'
        return

    w=w//5
    yx=((0,2),(1,2),(2,0),(2,1),(2,2),(2,3),(2,4),(3,1),(3,2),(3,3),(4,1),(4,3))
    for i,j in yx:
        solve(w,y+i*w,x+j*w)

n=int(input())
if n==0: 
    print('*')
    exit(0)

W=5**n
result=[[' ']*W for _ in range(W)]

solve(W,0,0)
for r in result:
    print(''.join(r))