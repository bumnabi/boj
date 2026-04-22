#31964 반품 회수,실버1
n = int(input())
x = list(map(int, input().split()))
t = list(map(int, input().split()))

delay_time = 0
# 올때의 택배차량 지연시간을 계산한다. 
for i in range(n-1,-1,-1):
    # 택배차량이 정상 주행할때의 주행시간(run time)을 구한다. 
    # 이때 지연시간이 있으면 그 만큼을 더해줘야 한다.
    # 현재시간 = 반환점 시간 + 반환점과 현재 위치간의 시간차 + 지연시간 
    run_time = x[-1] + x[-1]-x[i] + delay_time
    #print("run_time", run_time, delay_time )

    # 주행시간보다 t[i]이 더 크면 delay_time 이 발생한다. 
    if t[i] > run_time:
        delay_time = delay_time + t[i] - run_time
        #print("delay_time", i, t[i], delay_time )

# 마지막 집까지 거리를 왕복하는 시간 + delay_time 하면 차고지에 도착하는 시간이 된다.
print(x[-1]*2 + delay_time )