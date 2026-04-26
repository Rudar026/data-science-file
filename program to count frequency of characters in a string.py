text = input("Enter a string: ")
char = input("Enter a character: ")

count = 0

for ch in text:
    if ch == char:
        count = count + 1

print("Frequency of", char, "is:", count)