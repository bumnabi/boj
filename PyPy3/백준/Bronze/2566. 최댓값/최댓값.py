arr=[]
col,row=-1,-1

for i in range(9):
    arr.append(list(map(int,input().split())))

max1=-1
for y in range(9):
    for x in range(9):
        if max1 < arr[y][x]:
            max1 = arr[y][x]
            row=y
            col=x 

print(max1)
print(row+1,col+1)