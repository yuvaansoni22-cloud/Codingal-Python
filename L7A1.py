# Asking Medical :
try:
  medical = input("Do you have a medical cause? [Y/N] ").strip() .upper()
# Nested Condition :
  if medical == 'Y':
    print("Your allowed.")
  else:
    attend = int(input("Enter your attendance:"))
    if attend >= 75:
        print("Your allowed")
    elif attend > 100:
        print("ENTER ONLY A PERCENTAGE BETWEEN 0 - 100!")
    elif attend < 0:
       print("No negative values allowed!")
    else:
        print("You are not allowed")
except ValueError:
   print("Type only Y/N")