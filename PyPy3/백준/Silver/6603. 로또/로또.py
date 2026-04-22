import itertools
while True: 
    arr = list(map(int,input().split()))
    if arr[0]==0: break
    for rotto in itertools.combinations(arr[1:],6):
        print(*rotto)
    print()
