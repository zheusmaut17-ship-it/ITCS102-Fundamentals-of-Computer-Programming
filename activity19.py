size = 5

# Upper part
for row in range(1, size + 1):
    for space in range(size - row):
        print("  ", end="")

    for num in range(row, 0, -1):
        print(num, end=" ")

    for num in range(2, row + 1):
        print(num, end=" ")

    print()

# Lower part
for row in range(size - 1, 0, -1):
    for space in range(size - row):
        print("  ", end="")

    for num in range(row, 0, -1):
        print(num, end=" ")

    for num in range(2, row + 1):
        print(num, end=" ")

    print()
