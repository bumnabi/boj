#득표수,입력순,번호 순으로 정렬
def sort_num_of_vote(arr):
    arr.sort()

#후보자 번호순으로 정렬
def sort_candidate(arr):
    arr.sort(key=lambda x:(x[2]))

#액자가 가득 찾는지 판단
def is_full(arr):
    for i in arr:
        if i[0]==0: 
            return False 
    
    return True 

#후보 번호를 찾고 업데이트 
#후보가 없으면 False
def find_and_update(arr,number):
    for i in arr:
        if i[2]==number: 
            i[0]+=1
            return True 
    return False

def sol(vote):
    order=1
    #[득표수(number of vote),입력순서,후보번호]
    frame=[[0,0,0] for _ in range(N)]

    #모든 투표에 대한 처리
    for v in vote:
        # v후보에 대한 업데이트
        if not find_and_update(frame,v):
            #업데이트를 실패했으면 .. 

            #득표순으로 정렬 
            sort_num_of_vote(frame)
            #득표가 가장 낮은 [0]번 값을 v로 교체
            frame[0]=[1,order,v]
            #입력순을 증가
            order+=1

    # 후보자 번호로 정렬 
    sort_candidate(frame)
    # 빈칸이 아니면 후보자 번호 출력
    for i in frame:
        if i[2]!=0: print(i[2],end=' ')

#입력
N=int(input())
M=int(input())
vote=list(map(int,input().split()))

sol(vote)