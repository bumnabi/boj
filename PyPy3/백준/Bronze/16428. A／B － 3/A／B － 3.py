#16428 A / B - 3
A, B = map(int, input().split())
c = A // B
d = A % B

if d < 0:
    c += 1
    d -= B

print(c)
print(d)