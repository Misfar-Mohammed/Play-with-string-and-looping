text = input("Enter your text : ")

words = 0
characters = 0
in_word = False

for ch in text:
    if ch != " ":
        characters += 1
        if in_word == False:
            words += 1
            in_word = True
    else:
        in_word = False

print("Words =", words)
print("Characters =", characters)