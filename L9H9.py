num = int(input("Enter a number, i will reverse it."))
reverse = 0
while num > 0:
    digit = num % 10 #Divides num by 10 and sees only the remainder and stores it, like: 1234 divided by 10 is 123, remainder 4, so digit is 10
    reverse = reverse * 10 + digit # Right now, reverse is 0, so basically reverse will change its value every time the loop happens like 1234, digit is 4, so 0 * 10 is 0, + digit? 4. so now reverse = 4. now it cuts of 4, so now since the remainder of 123 / 10 is 3, digit is now 3. now it is 4 * 10 + 3. 43, repeated will make it 4321.
    num = num // 10 #Floor division leaves the decimal, because of this python cancels the last digit and continues.
print("The reverse number of", num, "is", reverse)