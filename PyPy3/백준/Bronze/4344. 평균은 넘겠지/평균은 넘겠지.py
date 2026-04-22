N=int(input())

for i in range(N):
    x=list(map(int,input().split()))[1:]

    avg=sum(x)/len(x)
    cnt=0
    for i in x:
        if avg<i:
            cnt+=1
    print(f'{cnt*100/len(x):0.03f}%')