def calc_brightness_range():
    prev_range=arr[0]
    for i in range(N):
        if i == N-1:
            gap = (L-arr[i])
            next_range = gap
        else:
            gap = (arr[i+1]-arr[i])
            next_range = gap // 2
        
        bright_range.append( [min(prev_range,next_range),max(prev_range,next_range)] )
        if gap % 2 ==0:
            prev_range = next_range-1 
        else:
            prev_range = next_range

def input_brightness():
    brighness[0]=N
    total_cnt=N
    for i in range(1, L+1):
        for j in range(len(bright_range)):
            r1,r2=bright_range[j]
            if r1>=1:
                bright_range[j][0]-=1
                bright_range[j][1]-=1
                brighness[i]+=2 
                total_cnt+=2
            elif r2>=1:
                bright_range[j][1]-=1
                brighness[i]+=1
                total_cnt+=1
            
        if total_cnt>=K:
            #print(brighness[:20])
            return 

def print_brightness():
    i=0
    cnt=0
    while True:
        if cnt + brighness[i] < K and brighness[i]:
            for _ in range(brighness[i]):
                print(i)
        elif brighness[i]:
            for _ in range(K-cnt):
                print(i)
            break 
        cnt += brighness[i]
        i+=1

    #print(brighness[:20])
if __name__ == "__main__":

    #input & init variables 
    L,N,K=map(int,input().split())
    arr=list(map(int,input().split()))
    max_k=500000
    bright_range =[]
    brighness=[0]*max_k

    #call function 
    calc_brightness_range()
    input_brightness()
    print_brightness()