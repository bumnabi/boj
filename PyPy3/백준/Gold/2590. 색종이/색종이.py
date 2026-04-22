paper=[0]+[int(input()) for _ in range(6)]

ans=paper[6]+paper[5]+paper[4]
paper[1]-=min(paper[5]*11,paper[1])

if paper[2]<=paper[4]*5:
    for i in range(paper[4]):
        if paper[2]>=5:
            paper[2]-=5
        else:
            paper[1]-=min(36-4*4-2*2*paper[2],paper[1])
            paper[2]=0
else:
    paper[2]-=paper[4]*5

ans+=paper[3]//4
paper3_remain=paper[3]%4
if paper3_remain!=0:
    ans+=1
    if paper3_remain==1: #남은 3x3이 한장, 나머지 3칸이 여유
        paper[1]-= min(36-3*3*1-2*2*min(5,paper[2]),paper[1])
        paper[2]-=min(paper[2],5)
    elif paper3_remain==2:
        paper[1]-= min(36-3*3*2-2*2*min(3,paper[2]),paper[1])
        paper[2]-=min(paper[2],3)
    else: #남은 3x3이 3장(공간이필요), 나머지 1칸이 여유
        paper[1]-= min(36-3*3*3-2*2*min(1,paper[2]),paper[1])
        paper[2]-=min(paper[2],1)

# print('3----',ans,paper)
ans+=paper[2]//9
paper2_remain=paper[2]%9
if paper2_remain!=0:
    ans+=1
    paper[1] -= min(36-2*2*paper2_remain,paper[1])

ans+=paper[1]//36
if paper[1]%36:
    ans+=1

print(ans)