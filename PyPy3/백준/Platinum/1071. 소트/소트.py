
def prt_v(n):
    if tbl[n]!=0:
        print(n,end=' ')
        tbl[n]-=1

def next_no_zero(idx=0):
    for i in range(idx,len(tbl)):
        if tbl[i]!=0:
            return i 
    return -1 

def fn():
    #숫자 종류가 2개가 아니면 첫번째 값 출력
    num_cnt = 1001-tbl.count(0)
    prev_v=-10

    #print('>>',num_cnt)
    for i in range(0,len(tbl)):
        num_cnt = 1001-tbl.count(0)

        #남은 숫자가 2개 이고 연속된 숫자이면 예외처리
        if num_cnt==2:
            i=next_no_zero()
            j=next_no_zero(i+1)

            if i+1==j:
                i,j=j,i
                for _ in range(tbl[i]):
                    prt_v(i)
                for _ in range(tbl[j]):
                    prt_v(j)
                break
                
        i=next_no_zero()
        if i==-1: break
        if prev_v+1 == i:
            i=next_no_zero(i+1)

        prt_v(i)
        prev_v = i

#init & input
n=int(input())
l=list(map(int,input().split()))
tbl=[0]*1001

#number cnt
for i in l:
    tbl[i]+=1

fn()