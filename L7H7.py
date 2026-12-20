print(" ======================= ENROLLMENT FOR CLASS 10! ========================================")
age = int(input("Enter your age :"))
if 10 <= age <= 20:
    print("YOU ARE ALLOWED AND CERTIFIED FOR GRADE 10!")
elif age < 10 or age > 20:
    print("You are not allowed in Grade 10.")
elif age < 0:
    print("Invalid age.")
else:
    print("ONLY ENTER AN INTEGER!")