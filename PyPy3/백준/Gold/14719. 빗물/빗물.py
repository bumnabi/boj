def update_U(l,l_i,r,r_i):
    # 이전 left중에 r보다 크거나, r보다는 작지만 l보다 큰 값중 가장 큰값을 left로 설정!!
    remove_cnt=0
    max_l=l
    max_l_i=l_i
    if l>=r:
        U.append( ((l_i,l),(r_i,r))  )
    else:
        for i in range(len(U)-1,-1,-1):
            if U[i][0][1] >= r:
                max_l=U[i][0][1]
                max_l_i=U[i][0][0]
                remove_cnt=len(U)-i
                break
            else:
                if max_l<U[i][0][1]:
                    max_l=U[i][0][1]
                    max_l_i=U[i][0][0]
                    remove_cnt=len(U)-i

        for i in range(remove_cnt):
            U.pop()
        U.append(((max_l_i,max_l),(r_i,r)) )



H,W=map(int,input().split())
l=list(map(int,input().split()))

U=[]
left,mid,right=-1,-1,-1
left_i,right_i=-1,-1
mode='R'
firstright=True
for i,v in enumerate(l):
    if mode=='R':
        if right<v:
            right=v
            right_i=i
        elif right>v:
            if firstright:
                firstright=False
                left=right
                left_i=right_i
                right=-1
            else:
                if U:
                    left = U[-1][1][1]
                    left_i = U[-1][1][0]
                
                update_U(left,left_i,right,right_i)
                right=-1
            mode='M'
            mid=v
    elif mode=='M':
        if mid<v:
            mode='R'
            right=v
            right_i=i
        elif mid>v:
            mid=v

if left !=-1 and right!=-1:
    if U:
        left = U[-1][1][1]
        left_i = U[-1][1][0]
    update_U(left,left_i,right,right_i)

# print(U)
s_idx=0
ans=0
for s,e in U:
    level=min(l[s[0]],l[e[0]])
    for i in range(s[0],e[0]):
        if level>l[i]:
            ans+=(level-l[i])
print(ans)