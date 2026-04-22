s=input()
for i in s:
    a=ord(i)-3
    a+= 26 if a<65 else 0
    print(chr(a),end='')