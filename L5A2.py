num = int(input("For how much money did you buy an object for?"))
u = int(input("And for how much money did you sell it for?"))
if num < u:
    print("PROFIT, by:", num - u)
else:
    print("LOSS BY:", num - u)