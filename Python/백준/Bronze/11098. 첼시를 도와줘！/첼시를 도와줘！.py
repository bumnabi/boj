for _ in range(int(input())):
    l=[]
    for _ in range(int(input())):
        a,b=input().split()
        l.append((int(a),b))
    l.sort(reverse=True)
    print(l[0][1])