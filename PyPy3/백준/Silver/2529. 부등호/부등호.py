# a < b > c 
# a 자리에는 a보다 큰수가 1개 있으므로, 가장 큰수 보다 -1 만큼 작은수 까지 올수 있다.
# b 자리에는 a,c 보다 큰수 이므로, 가장 작은수보다 2 만큼 큰 수부터 올수 있다.

# 각 수에서 가능한 상한 하한을 구할 수 있는데, 
# 상한 하한을 알면 가능한 수 중 가장 큰값 작은값을 구하면 된다.
# 문제 예시의 available 테이블 : left 갯수보다 보다 커야 하고, right 갯수보다 작아야 한다
#       a > b < c
# left  1   0   1
# right 0   2   0
# a자리는 오른쪽에서 1개 보다 커야 하고 오른쪽에서 0개보다 작아야 하므로 1~9 
# b자리는 오른쪽에서 0개보다 커야 하고, 왼쪽에서 2개보다 작아야 하므로 0~7
# c자리는 오른쪽에서 1개 보다 커야 하고 오른쪽에서 0개보다 작아야 하므로 1~9 
# 앞쪽 자리부터 가능한 숫자중 최대,최소 값을 취하고 remove로 삭제를 한다. 
# 그런 이후에 테이블을 다시 구한다. 
# 왜냐하면  > > > > 와 같이 연속된 구간에 대한 값이 모두 달라지기 때문이다. 

# 2번째 예시에 대한 테이블
#      a>b>c<d<e>f>g<h<i<j
#left  2 1 0 1 4 1 0 1 2 3 
#right 0 1 4 1 0 1 5 2 1 0

#availble table을 채운다.
#start : 시작 index
#tbl : available table 
#s : 부등호 기호 리스트
def check(start, tbl, s):
    prev=''
    #시작 위치부터 끝까지 훓으면서 tbl을 채운다.
    for i in range(start, n):
       
        if s[i]=='>':
             # > 이면 i + 1 번째 값이 i 보다 작은값으로,i+1값의 right 값 변경
            tbl[i+1][1]=tbl[i][1]+1
            #마지막 항목이면 
            if i==n-1:
                #>>> 처럼 s가 끝난 상황 역으로 돌아가면서 > [0]번 항목 left 값을 채운다
                for j in range(i,-1,-1):
                    if s[j]!='>': break 
                    tbl[j][0]=tbl[j][0] + tbl[j+1][0]+1

            # <<<< > 가 나온 상황, <<<< 구간을 훓으며 [1]값 right 값을 업데이트 한다.
            if s[i]!=prev:
                for j in range(i-1,-1,-1):
                    if s[j]!=prev: break 
                    tbl[j][1]=tbl[j][1]+tbl[j+1][1]+1  

        else: # '<'
            # < 이면 i + 1 번째 값이 i 보다 큰값으로,i+1값의 left 값 변경
            tbl[i+1][0]=tbl[i][0]+1
            ##마지막 항목이면 
            if i==n-1:
                #<<< 처럼 s가 끝난 상황 역으로 돌아가면서 < [1]번 항목 right 값을 채운다
                for j in range(i,-1,-1):
                    if s[j]!='<': break 
                    tbl[j][1]=tbl[j][1]+tbl[j+1][1]+1
            # >>>> < 가 나온 상황,  >>>> 구간을 훓으며 [0]값 left 값을 업데이트 한다.
            if s[i]!=prev:
                for j in range(i-1,-1,-1):
                    if s[j]!=prev: break 
                    tbl[j][0]=tbl[j][0]+tbl[j+1][0]+1

        prev=s[i]

#input & init
n=int(input())
s=input().split()

nums_min=list(range(0,10))
nums_max=list(range(0,10))
ans_min=[]
ans_max=[]

for i in range(n+1):
    #availb table은 매번 갱신한다
    available = [[ 0,0] for _ in range(n+1)]
    check(i,available,s)
    
    #left는 [0]
    left=available[i][0]
    #right가 [1] 값이 0일때는 최대값 10으로 지정
    right = -available[i][1] if available[i][1] else 10
    #slicing 결과의 최소값, 최대값을 취한다. 
    min1=nums_min[left:][0]
    max1=nums_max[:right][-1]
    #answer list에 추가 
    ans_min.append(min1)
    ans_max.append(max1)
    #추가한 숫자는 list에서 삭제한다.
    nums_min.remove(min1)
    nums_max.remove(max1)

#결과 출력
print(''.join(map(str,ans_max)))
print(''.join(map(str,ans_min))) 