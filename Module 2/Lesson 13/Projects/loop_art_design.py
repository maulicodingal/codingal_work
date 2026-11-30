print(" STAR PYRAMID PATTERN ")
 
num_of_rows = int(input("How many rows do you want in your rows for star pattern? "))
 
for i in range(num_of_rows):
    for j in range(i + 1):
        print("*", end="")
print()
 
print(" FLOYD'S TRIANGLE ")
 
rows = int(input("How many rows do you want in your rows for Floyd's Triangle? "))
num = 1
 
for i in range(1, rows + 1):
    for j in range(1, i + 1):
        print(num, end=" ")
        num += 1
print()
 
print(" DIAMOND NUMBER PATTERN ")

row_size = int(input("How many rows do you want in your rows for diamond pattern? "))
 
if row_size % 2 == 0:
    half_rows = row_size // 2
else:
    half_rows = row_size // 2 + 1
 
space = half_rows - 1
 
for i in range(1, half_rows + 1):
    for j in range(1, space + 1):
        print(" ", end="")
 
    space -= 1
    num = 1
 
    for j in range(2 * i - 1):
        print(num, end="")
        num += 1
print()

print("The rest of the Pattern")
space = 1
 
for i in range(1, half_rows):
    for j in range(1, space + 1):
        print(" ", end="")
 
    space += 1
    num = 1
 
    for j in range(1, 2 * (half_rows - i)):
        print(num, end="")
        num += 1