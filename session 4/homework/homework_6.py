for row in range(1, 5):
    for column in range(row):
        print("*", end="")
    print()

for row in range(1, 4):
    for column in range(1, 4):
        print(row * column, end=" ")
    print()