def sol():
    y_arr.sort()
    x_arr.sort()
    y_center=y_arr[M//2]
    x_center=x_arr[M//2]

    answer=0
    for y,x in zip(y_arr,x_arr):
        answer+=(abs(y-y_center)+abs(x-x_center))
    print(answer)

if __name__=='__main__':
    N,M=map(int,input().split())

    y_arr=[]
    x_arr=[]
    for _ in range(M):
        y,x=map(int,input().split())
        y_arr.append(y)
        x_arr.append(x)

    sol()