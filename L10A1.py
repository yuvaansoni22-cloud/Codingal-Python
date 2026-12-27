word = input("Enter a word: ")
# Asking the user to find which character :
char = input("Enter the letter you want to check how many times it is in the word: ")
if len(char) > 1:
    print("Type only one character.")
if len(word) <= 1:
    print("That is a letter, not a word.")
i = 0
count = 0
while i < len(word):
    if word[i] == char:
        count = count + 1
    i = i + 1
print("The total number of", char, "'s occured", count, "times.")
    