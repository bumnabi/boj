from itertools import combinations as comb
def count_jamo(s):
    ja,mo=0,0
    for i in s:
        if i in 'aeiou': mo+=1 
        else: ja+=1 
    return (ja,mo)

n,m=map(int,input().split())
arr=sorted(input().split())

for i in comb(arr,n):
    ja,mo=count_jamo(i)
    if ja>=2 and mo>=1:
        print(''.join(i))