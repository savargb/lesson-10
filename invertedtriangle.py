row = int(input("Enter the rows of the inverted triangle: "))
for i in range(row, 0, -1):
    spaces = row - i
    stars = 2 * i -1
    print(" " * spaces + "*" * stars)