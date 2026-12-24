num = int(input("Enter an armstrong number, I will find if it is an armstrong number or not. "))
temp = num
sum = 0
while temp > 0:
    digit = temp % 10
    sum += digit ** 3
    temp = temp // 10
if num == sum:
  print("It is an armstrong number.")
else:
  print("It is not an armstrong number.")