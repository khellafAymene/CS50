from cs50 import get_int
while True:
    Height = get_int("Height: ")
    if Height < 9 and Height > 0:
        break

for i in range(Height):
    a = i+1
    b = Height-a
    print(" " * b + "#"*a)
