#주어진 arr에서 common 값 구간합을 구한다
def calc_partsum(arr,arr_sum):
    idx=0
    part_sum=0
    for i in range(1,arr[0]+2):
        #common 리스트 항목을 찾을때까지의 합을 arr_sum에 저장한다.
        if arr[i]==common[idx]:
            arr_sum[idx]=part_sum+common[idx]
            part_sum=0
            idx+=1

            # if idx>=len(arr_sum): break
        else:
            part_sum+=arr[i]

while True:
    #입력
    a1=list(map(int,input().split()))
    if a1[0]==0: break
    a2=list(map(int,input().split()))

    #길이 정보를 제외하고 교집합을 구한다
    common=list(set(a1[1:]) & set(a2[1:]))
    common.sort()

    #마지막항목까지 합을 구하기 위해서 공통적으로 0을 붙여준다 
    common+=[0]
    a1+=[0]
    a2+=[0]

    #누적합을 저장할 리스트 선언
    a1_sum=[-1]*(len(common))
    a2_sum=[-1]*(len(common))

    #공통항목까지의 누적합을 저장한다
    calc_partsum(a1,a1_sum)
    calc_partsum(a2,a2_sum)

    #각 공통값 구간끼리 비교하여 최대값을 취한다
    ans=0
    for i in range(len(common)):
        ans+=max(a1_sum[i],a2_sum[i])
    print(ans)