import time
print("=============CONGRATULATIONS MESSAGE!====================")
question = input("Type the word in lower case.")
print(f"You typed:{question}")
r = question.upper()
time.sleep(2)
print("MESSAGE:", r, "!")