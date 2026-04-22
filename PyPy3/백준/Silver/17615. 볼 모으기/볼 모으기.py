def sol(move,ball):
    cnt=0
    skip_tail=False 
    for c in ball:
        if not skip_tail and c==move:
            continue
        else:
            skip_tail=True 

        if c==move: cnt+=1
    return cnt 

N=int(input())
S=input()
case1=sol('B',S)
case2=sol('B',S[::-1])
case3=sol('R',S)
case4=sol('R',S[::-1])
print(min(case1,case2,case3,case4))