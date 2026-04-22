arr=[[0]*1001 for _ in range(1001)]
rect_list=[(0,0,0,0)]
n=int(input())+1
for i in range(1,n):
    x,y,w,h = map(int,input().split())
    rect_list.append((x,y,w,h))

    for y1 in range(y,y+h):
        for x1 in range(x,x+w):
            arr[y1][x1] = i

for i in range(1,n):
    x,y,w,h=rect_list[i]
    cnt=0
    for y1 in range(y,y+h):
        for x1 in range(x,x+w):
            if arr[y1][x1] == i:
                cnt+=1 
    print(cnt)