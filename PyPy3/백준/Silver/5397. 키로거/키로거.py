import sys

def sol(s):
    left = []
    right = []

    for char in s:
        if char == '<':
            if left:
                right.append(left.pop())
        elif char == '>':
            if right:
                left.append(right.pop())
        elif char == '-':
            if left:
                left.pop()
        else:
            left.append(char)
    
    # left는 순서대로, right는 역순으로 저장되어 있으므로 뒤집어서 합침
    print("".join(left) + "".join(reversed(right)))
for _ in range(int(input())):
    sol(input())