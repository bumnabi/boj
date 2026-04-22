W,H=map(int,input().split())
X,Y=map(int,input().split())
T=int(input())

remain_Y=T%(2*H)
remain_X=T%(2*W)

if remain_X < W-X:
    X+=remain_X
elif remain_X < W-X+W:
    remain_X-=(W-X)
    X=W-remain_X
else:
    remain_X-=(W-X)
    remain_X-=W
    X=remain_X

if remain_Y < H-Y:
    Y+=remain_Y
elif remain_Y < H-Y+H:
    remain_Y-=(H-Y)
    Y=H-remain_Y
else:
    remain_Y-=(H-Y)
    remain_Y-=H
    Y=remain_Y

print(X,Y)