try:
  # Variable :
  num = int(input("Enter a number:"))
  # Conditional Statements :
  if num > 15:
    print("It is greater than 15")
    print("I am if block")
  if num == 15:
    print("The number is equal to 15.")
    print("I am if block")
  # Else block
  else:
    print("The number is smaller than 15. ")
    print("I am else block")
# Safety Measures :
except ValueError:
  print("ONLY INTEGER.")