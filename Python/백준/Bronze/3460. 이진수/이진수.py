for _ in range(int(input())):
    s=bin(int(input()))[2:][::-1]
    for i,v in enumerate(s):
        if v=='1': print(i,end=' ' )
    print()