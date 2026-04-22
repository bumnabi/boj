WIDTH=int(input())
arr =[[' ']*(2*WIDTH-1) for _ in range(WIDTH)]
def triangle(y,x,w):
    if w==3:
        for i,row in enumerate(['*','* *','*****']):
            ny,nx=y+i,x-i  
            for v in row:
                arr[ny][nx]=v 
                nx+=1
        return 
    triangle(y,x,w//2)
    triangle(y+w//2,x-w//2,w//2)
    triangle(y+w//2,x+w//2,w//2)

triangle(0,WIDTH-1,WIDTH)
for row in arr:
    print(*row,sep='')