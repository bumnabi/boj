arr=[input().split() for _ in range(10)]

for y in range(10):
    for x in range(10):
        if arr[y][0]!=arr[y][x]: break 
    else:
        print(1)
        break
else:
    for x in range(10):
        for y in range(10):
            if arr[0][x]!=arr[y][x]: break 
        else:
            print(1)
            break
    else:
        print(0)