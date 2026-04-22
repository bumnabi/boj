def fold_R(y_start,y_end,left,right):
    for y in range(y_start,y_end+1):
        L,R=left,right
        while L < R:
            for i in range(4):
                i2={0:1,1:0,2:3,3:2}
                for data in tbl[y][L][i]:
                    tbl[y][R][i2[i]].append(data.copy())
            
                tbl[y][L][i]=[[]]
            L+=1
            R-=1

def fold_L(y_start,y_end,left,right):
    for y in range(y_start,y_end+1):
        L,R=left,right
        while L < R:
            for i in range(4):
                i2={0:1,1:0,2:3,3:2}
                for data in tbl[y][R][i]:
                    tbl[y][L][i2[i]].append(data.copy())
            
                tbl[y][R][i]=[[]]
            L+=1
            R-=1

def fold_D(top,bottom,x_start,x_end):
    for x in range(x_start,x_end+1):
        T,B=top,bottom
        while T < B:
            for i in range(4):
                i2={0:2,1:3,2:0,3:1}
                for data in tbl[T][x][i]:
                    tbl[B][x][i2[i]].append(data.copy())
            
                tbl[T][x][i]=[[]]
            T+=1
            B-=1

def fold_U(top,bottom,x_start,x_end):
    for x in range(x_start,x_end+1):
        T,B=top,bottom
        while T < B:
            for i in range(4):
                i2={0:2,1:3,2:0,3:1}
                for data in tbl[B][x][i]:
                    tbl[T][x][i2[i]].append(data.copy())
            
                tbl[B][x][i]=[[]]
            T+=1
            B-=1

def solution():
    cur_y,cur_x=0,0
    w,h=W,W
    for op in fold:
        if op=='R':
            fold_R(cur_y,cur_y+h-1,cur_x, cur_x+w-1)
            w//=2
            cur_x+=w

        elif op=='L':
            fold_L(cur_y,cur_y+h-1,cur_x, cur_x+w-1)
            w//=2

        elif op=='D':
            fold_D(cur_y,cur_y+h-1,cur_x, cur_x+w-1)
            h//=2
            cur_y+=h
        elif op=='U':
            fold_U(cur_y,cur_y+h-1,cur_x, cur_x+w-1)
            h//=2

    #sort & print answer
    tbl[cur_y][cur_x][hole].sort()
    for y,x,h in tbl[cur_y][cur_x][hole]:
        print(h,end=' ')
        if x==(W-1): print()

if __name__=='__main__':
    # input & init global var
    K=int(input())
    W=2**K
    fold=input().split()
    hole=int(input())

    tbl=[]
    for y in range(W):
        row=[]
        for x in range(W):
            cell=[]
            for i in range(4):
                cell.append([[y,x,i]])
            row.append(cell)
        tbl.append(row)

    solution()