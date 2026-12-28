try:
  print("                               RIGHT ANGLE STAR PATTERN (*)")
  question = int(input("Enter the amount of rows you want."))
  if question < 0:
    print("No negative values.")
except ValueError:
  print("Only number.")
for i in range(question):
    for j in range(i+1):
       print("*", end=" ")
    print()