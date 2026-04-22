def star(y,x):
    s=['***','* *','***']
    for y1 in range(3):
        for x1 in range(3):
            arr[y+y1][x+x1]=s[y1][x1]

def draw(y,x,w):
    if w==3:
        star(y,x)
        return
    d=w//3
    for y1 in range(3):
        for x1 in range(3):
            if x1==1 and y1==1: continue
            draw(y+d*y1,x+d*x1,d)

if __name__=='__main__':
    N=int(input())

    arr=[[' ']*N for _ in range(N)]
    draw(0,0,N)

    for row in arr:
        print(*row,sep='')