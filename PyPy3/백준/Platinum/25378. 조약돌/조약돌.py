#25378 조약돌, 골드1

n = int(input())
stone =list(map(int,input().split()))

def fn_stone_move(i):
    global ans
    next = []
    for x in remain:
        if x <= stone[i]:
            a=stone[i]-x
            
            if a==0:
                ans -=1 
                return []
            else:
                next.append(a)
    
    next.append(stone[i])
    return next.copy()

ans = n 
remain = [stone[0]]
for i in range(1,n):
    remain = fn_stone_move(i)
    #print(remain)

print(ans)

