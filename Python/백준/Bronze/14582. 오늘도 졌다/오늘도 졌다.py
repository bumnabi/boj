a=list(map(int,input().split()))
b=list(map(int,input().split()))

a_lead=False
a_s=b_s=0

for i,j in zip(a,b):
    a_s+=i
    if a_s>b_s: a_lead=True

    b_s+=j

if a_s<b_s and a_lead:
    print('Yes')
else:
    print('No')