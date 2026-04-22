import copy
import sys
sys.setrecursionlimit(10000)

def read(N,arr_list):
    for y in range(N):
        row=list(map(int,input().split()))
        for x,v in enumerate(row):
            arr_list[y][x]=v

def PRT(src):
    print('='*10)
    print(*src,sep='\n')

def rotate(src):
    n_arr=copy.deepcopy(src)
    for i in range(N-1,-1,-1):
        for j in range(i+1):
            src[j+N-1-i][N-1-i] = n_arr[i][j]

    return diff(src,arr_b)

def mirror(src):
    for y in range(1,N):
        for x in range((y+1)//2):
            src[y][x],src[y][y-x]=src[y][y-x],src[y][x]
    return diff(src,arr_b)

def diff(src,tgt):
    rtn=0
    for y in range(N):
        for x in range(y+1):
            if src[y][x]!=tgt[y][x]:
                rtn+=1
    return rtn

patten_lib=[]
def compare_allcase(src,prev_op):
    global answer

    if src not in patten_lib:
        patten_lib.append(copy.deepcopy(src))
    else:
        return INF

    if prev_op=='R':
        temp=copy.deepcopy(src)
        answer=min(mirror(temp),answer)
        compare_allcase(temp,'M')

        temp=copy.deepcopy(src)
        answer=min(rotate(temp),answer)
        compare_allcase(temp,'R')
    elif prev_op=='M':
        temp=copy.deepcopy(src)
        answer=min(rotate(temp),answer)
        compare_allcase(temp,'R')

N=int(input())
arr_a=[[0]*N for _ in range(N)]
arr_b=[[0]*N for _ in range(N)]
INF=10**10
answer=INF

read(N,arr_a)
read(N,arr_b)

answer=diff(arr_a,arr_b)
compare_allcase(arr_a,"R")

print(answer)