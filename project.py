import random
secret = random.randint(1,15)
lives = 5
while lives > 0:
  a = int(input("Guess the secret number"))
  if a == secret:
    print("Correct")
    print("YOU WON IN", lives, "LIVES!")
  elif a > secret:
    print("Hot!")
    lives -= 1
    print("You only have", lives, "LIVES!")
  elif a == secret - 1:
    print("VERY HOT!")
    lives -= 1
    print("You only have", lives, "LIVES!")
  elif a == secret - 10:
    print("Cold")
    lives -= 1
    print("You only have", lives, "LIVES!")
  else:
    print("VERY COLD")
    lives -= 1
    print("You only have", lives, "LIVES!")