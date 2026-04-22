n=int(input())
l=list(map(int,input().split()))

tbl=[0]*10
tbl[0]=-1
left,right=0,0
left_value=l[0]
tbl[left_value]=1

for v in l[1:]:
    tbl[v]+=1
    right+=1
    if tbl.count(0) < 7:
        left+=1
        tbl[left_value]-=1
        left_value=l[left]
    #print(tbl,left,right,left_value)

print(right-left+1)