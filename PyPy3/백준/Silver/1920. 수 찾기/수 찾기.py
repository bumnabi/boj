#1920 수 찾기
#실버 4

#값 입력
n = int(input())
nums = list(map(int,input().split()))
nums.sort()

m = int(input())
tar_nums = list(map(int,input().split()))

#binary search 함수
def binry_search(arr,target):
    start=0
    end=n-1 

    while start <= end:
        mid = (start+end) //2 

        if arr[mid] == target:
            return True
        elif arr[mid] > target:
            end = mid - 1
        else:
            start = mid + 1 
    
    return False 

# target number search and print result 
for i in tar_nums:
    if binry_search(nums,i):
        print(1)
    else:
        print(0)