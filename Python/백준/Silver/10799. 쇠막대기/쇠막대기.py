import sys

# 입력 받기
data = sys.stdin.readline().strip()
stack = []
count = 0

for i in range(len(data)):
    if data[i] == '(':
        stack.append('(')
    else:
        # 일단 스택에서 하나를 꺼냄 (짝을 맞춤)
        stack.pop()
        # 레이저인 경우
        if data[i-1] == '(':
            count += len(stack)
        # 막대기의 끝인 경우
        else:
            count += 1

print(count)