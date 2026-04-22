def mii():
    return map(int,input().split())

H,W=mii()
tbl=[list(mii()) for _ in range(H)]

ans=W*H*2  #윗면, 밑면 면적= W*H*2

# 위에서 바로볼때를 기준으로 동서남북 4가지 방향에 대한 면적 계산
# 가장 바깥쪽은 보이는 그대로, 그 뒷열부터는 앞열보다 큰 만큼 면적에 누적

#East면
t=0
for y in range(H-1,-1,-1):  
    for x in range(W-1,-1,-1):
        if x==W-1: t+=tbl[y][x]
        else:
            gap=tbl[y][x]-tbl[y][x+1]
            if gap>0: t+=gap
ans+=t 

#West 면
t=0
for y in range(H):
    for x in range(W):
        if x==0: t+=tbl[y][x]
        else:
            gap=tbl[y][x]-tbl[y][x-1]
            if gap>0: t+=gap
ans+=t

#South면
t=0
for x in range(W-1,-1,-1):
    for y in range(H-1,-1,-1):
        if y==H-1: t+=tbl[y][x]
        else:
            gap=tbl[y][x]-tbl[y+1][x]
            if gap>0: t+=gap
ans+=t 

#North 면
t=0
for x in range(W):
    for y in range(H):
        if y==0: t+=tbl[y][x]
        else:
            gap=tbl[y][x]-tbl[y-1][x]
            if gap>0: t+=gap
ans+=t

print(ans)