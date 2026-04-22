def solve(a,b):
    m=max(len(a),len(b))
    a1=(m-len(a))*'1'+a
    b1=(m-len(b))*'1'+b
    r=''
    for i,j in zip(a1,b1):
        r+=str(int(i)*int(j))

    print( int( r==str(int(a)*int(b))))

for _ in range(int(input())):
    a,b=input().split()
    solve(a,b)