x,y=map(int,input().split())

mok=y*100//x
if mok>=99:
    print(-1)
else:    
    ans=(y*100-x*(mok+1))/((mok+1)-100)
    i_ans=int(ans)
    if ans==i_ans:
        print(i_ans)
    else:
        print(i_ans+1)