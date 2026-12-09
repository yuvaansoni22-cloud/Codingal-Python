try:
  print("Enter your marks in 4 subjects:")
  math = int(input("Maths:"))
  science = int(input("Science:"))
  english = int(input("English:"))
  hindiorfrench = int(input("Hindi/French:"))
  sum = math + science + english + hindiorfrench
  percent = (sum/400)*100
  print("PERCENTAGE:", percent)
except ValueError:
  print("ONLY INTEGER!")