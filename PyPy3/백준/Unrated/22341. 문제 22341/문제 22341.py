#22341 사각형 면적,브론즈 2
n,c = map(int,input().split())

nx=ny=n 
for i in range(c):
    x,y = map(int,input().split())

    if x > nx:
        x = nx 
    if y > ny:
        y = ny 

    if x * ny >= y * nx:
        nx = x
    else:
        ny = y 

print(nx*ny)