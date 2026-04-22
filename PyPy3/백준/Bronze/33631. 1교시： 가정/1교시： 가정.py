storage=list(map(int,input().split()))
min_required=list(map(int,input().split()))

cookie=0
for _ in range(int(input())):
    id,n=map(int,input().split())
    if id==1:
        for i in range(4):
            if storage[i]<min_required[i]*n:
                print('Hello, siumii')
                break
        else:
            for i in range(4):
                storage[i]-=min_required[i]*n
            cookie+=n
            print(cookie)
    else:
        storage[id-2]+=n
        print(storage[id-2])