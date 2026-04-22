while True:
    s=input()

    if s=='.': break
    stack=[]
    for i in s:
        if i in '([':
            stack.append(i)
        elif stack and stack[-1]=='(' and i==')':
            stack.pop()
        elif stack and stack[-1]=='[' and i==']':
            stack.pop()
        elif i in ')]':
            stack.append(i)
    
    print('no' if stack else 'yes')