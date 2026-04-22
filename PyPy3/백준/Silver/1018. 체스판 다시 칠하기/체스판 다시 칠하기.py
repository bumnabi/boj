
def sol():
    ok=[[ 'WBWBWBWB','BWBWBWBW','WBWBWBWB','BWBWBWBW','WBWBWBWB','BWBWBWBW','WBWBWBWB','BWBWBWBW'],
        [ 'BWBWBWBW','WBWBWBWB','BWBWBWBW','WBWBWBWB','BWBWBWBW','WBWBWBWB','BWBWBWBW','WBWBWBWB']]

    rtn=100000
    for y_s in range(H-8+1):
        for x_s in range(W-8+1):
            for i in range(2):
                cnt=0
                for y in range(8):
                    for x in range(8):
                        if arr[y_s+y][x_s+x]!=ok[i][y][x]: cnt+=1 
                rtn=min(rtn,cnt)
    return rtn

H,W=map(int,input().split())

arr=[]
for _ in range(H):
    arr.append(input())

print(sol())