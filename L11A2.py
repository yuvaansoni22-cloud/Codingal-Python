num = 1
q = int(input("Enter the amount of rows you want:"))
for i in range(1, q+1):
    for j in range(1, i+1):
        print(num, end=" ")
        num = num + 1
    print()