for _ in  range(int(input())):
    a,b=input().split()
    l=[]
    for i,j in zip(a,b):
        k=ord(j)-ord(i)
        l.append( 26+k if k<0 else k )
    print('Distances:',*l)