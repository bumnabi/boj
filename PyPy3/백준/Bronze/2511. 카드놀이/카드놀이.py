al=list(map(int,input().split()))
bl=list(map(int,input().split()))

a_sum=0
b_sum=0
last_win='D'

for a,b in zip(al,bl):
    if a>b:
        a_sum+=3
        last_win='A'
    elif b>a:
        b_sum+=3
        last_win='B'
    else:
        a_sum+=1
        b_sum+=1

print(a_sum,b_sum)
if a_sum>b_sum:
    print('A')
elif a_sum<b_sum:
    print('B')
else:
    print(last_win)