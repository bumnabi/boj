H,W=map(int,input().split())

if H==2 and W>=2:
    print(2)
    print(2,1)
elif  H>=3 and W==2:
    print(3)
    print(2,1)

else:
    W_cnt=W//2
    if W%2==0:
        W_cnt-=1
    
    H_cnt=H//2 
    if H%2==0:
        H_cnt-=1 

    cycle_cnt=min(H_cnt,W_cnt)

    answer = cycle_cnt * 4
    W_remain = W-2*cycle_cnt
    H_remain = H-2*cycle_cnt

    #print(cycle_cnt,W_remain,H_remain)
    if W_remain==H_remain==1:
        print(answer)
        print(cycle_cnt+1,cycle_cnt+1)
    elif W_remain==1 and H_remain>1:
        print(answer+1)
        print(cycle_cnt+H_remain,cycle_cnt+1)
    elif H_remain==2 and W_remain>=2:
        print(answer+2)
        print(cycle_cnt+2,cycle_cnt+1)
    elif W_remain==2 and H_remain>=3:
        print(answer+3)
        print(cycle_cnt+2,cycle_cnt+1)
    else: # H_remain==1 and W_remain > 1
        print(answer)
        print(cycle_cnt+1,cycle_cnt+W_remain)