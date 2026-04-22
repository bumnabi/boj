ri=lambda x:int(x[::-1]) 
a,b=input().split()
print(max(ri(a),ri(b)))