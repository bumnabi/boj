import copy
from itertools import combinations as comb 

def add_dic(i,j,dic):
    if i in dic:
        dic[i].append(j)
    else:
        dic[i]=[j]

N=int(input())
A=list(map(int,input().split()))

dic={}
for i,j in comb(A,2):
        if i*2==j:
            add_dic(i,j,dic)
        elif j*2==i:
            add_dic(j,i,dic)

        if i*3==j:
            add_dic(j,i,dic)
        elif j*3==i:
            add_dic(i,j,dic)

for key in dic:
    dic2=copy.deepcopy(dic)
    ans=[key]
    while True:
        if key in dic2:
            value = dic2[key].pop()
            ans.append(value)
        else:
            break
        key=value

    if len(ans)==N:
        break

print(*ans)