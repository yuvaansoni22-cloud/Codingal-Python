try:
  # Assigning values :
  weight = float(input("What is your weight in kgs?"))
  height = float(input("What is your height in cms?"))
  BMI = weight / (height/100)**2
  # Conditional statements if elif else :
  if BMI <= 18.5:
      print("You are underweight")
  elif BMI <= 24.9:
      print("You are healthy.")
  elif BMI <= 29.9:
      print("You are overweight.")
  elif BMI <= 34.9:
      print("You are severely overweight.")
  elif BMI <= 39.9:
      print("You are obese")
  else:
      print("You are severely obese.")
except ValueError:
    print("Only float!")