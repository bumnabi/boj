def check(a):
    rtn=0
    for y in range(5):
        cnt=0
        for x in range(5):
            if not a[y][x]: cnt+=1 
        if cnt==5: rtn += 1

    for x in range(5):
        cnt=0
        for y in range(5):
            if not a[y][x]: cnt+=1 
        if cnt==5: rtn += 1

    cnt=0
    for i in range(5):
        if not a[i][i]: cnt+=1
    if cnt==5: rtn += 1

    cnt=0
    for i in range(5):
        if not a[i][4-i]: cnt+=1
    if cnt==5: rtn += 1

    return rtn

def update(a,n):
    for y in range(5):
        for x in range(5):
            if a[y][x]==n: 
                a[y][x]=0
                return

tbl=[list(map(int,input().split())) for _ in range(5)]
arr=[]
for _ in range(5):
    arr+=list(map(int,input().split()))

for i,n in enumerate(arr):
    update(tbl,n)
    if check(tbl)>=3:
        print(i+1)
        break