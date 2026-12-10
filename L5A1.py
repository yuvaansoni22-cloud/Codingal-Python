# Asking the question :
try:
  num = int(input("What number do you want to put?"))
# Making the conditional statement :
  if num >= 0:
    print("It is a positive number!")
  if num < 0:
    print("It is a negative number!")
except ValueError:
  print("ONLY INTEGER, NO DECIMAL OR STRING!")