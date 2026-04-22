def ys(a):
    rtn=(a//30)*10
    rtn+= 10 if a%30 else 0
    return rtn 

def ms(a):
    rtn=(a//60)*15
    rtn+= 15 if a%60 else 0
    return rtn

N=int(input())
l=list(map(int,input().split()))
ys_sum=0
ms_sum=0

for i in l:
    ys_sum += ys(i+1)
    ms_sum += ms(i+1)

if ys_sum==ms_sum:
    print(f'Y M {ys_sum}')
elif ys_sum<ms_sum:
    print(f'Y {ys_sum}')
else:
    print(f'M {ms_sum}')