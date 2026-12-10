try:
  # Variable Making :
  num = int(input("Enter a number:"))
  # Conditional Statements :
  if num %2 == 0:
    print("It is an even number")
  # Else block :
  else:
    print("It is an odd number.")
except ValueError:
  print("ONLY NUMBER.")