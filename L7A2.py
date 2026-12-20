# Variable :
units = int(input("How many units of electricity have you used?"))
# Statements :
if units < 50:
    amount = units * 3.25
    tax = 25
elif units <= 100:
    amount = units * 4.5
    tax = 45
elif units <= 200:
    amount = units * 7.6
    tax = 100
else:
    amount = units * 9.2
    tax = 200
result = amount + tax
print("Your total amount =%.2f" %result)