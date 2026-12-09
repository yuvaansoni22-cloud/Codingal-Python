try:
    # Calculation:
    amount = int(input("Enter the amount of money"))
    note1 = amount//100
    note2 = (amount%100)//50
    note3 = (amount%100)%50//10
    note4 = (amount%100)%50%10//5
    note5 = (amount%100)%50%10%5//1
    # Conclusion / Answer:
    print(f"Notes of 100 rupees:{note1}")
    print(f"Notes of 50 rupees:{note2}")
    print(f"Notes of 10 rupees:{note3}")
    print(f"Notes of 5 rupees:{note4}")
    print(f"Notes of 1 rupee:{note5}")
except ValueError:
    print("Only integers, no text or decimals.")