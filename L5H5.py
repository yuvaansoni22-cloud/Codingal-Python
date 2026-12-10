try:
  weather = int(input("What is the weather?"))
  if 0 <= weather <= 23:
    print("Wear heavy clothes.")
  else:
    print("Wear light clothes.")
except ValueError:
  print("Only number no text.")
