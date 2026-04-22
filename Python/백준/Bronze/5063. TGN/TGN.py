for _ in range(int(input())):
    r,c,e=map(int,input().split())
    if r==c-e:
        print('does not matter')
    elif r<c-e:
        print('advertise')
    else:
        print('do not advertise')