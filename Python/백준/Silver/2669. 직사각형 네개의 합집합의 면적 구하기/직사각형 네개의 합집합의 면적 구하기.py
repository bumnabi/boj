#2669, 실버1
tbl=[ [0 for _ in range(101)] for _ in range(101)]

def mark(t,x1,y1,x2,y2):
    for y in range(y1,y2):
        for x in range(x1,x2):
            t[y][x] = 1

for i in range(4):
    x1,y1,x2,y2 = map(int, input().split())
    mark(tbl,x1,y1,x2,y2)

ans = 0
for row  in tbl:
    ans += sum(row)

print(ans)