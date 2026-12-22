text = input("enter string : ")
word = input("enter word : ")
text = text.casefold()
word = word.casefold()

print(f"Word found: {word in text}")
print(f"Total occurrences: {text.count(word)}")
print(f"First occurrence index: {text.find(word)}")
print(f"Last occurrence index: {text.rfind(word)}")
print(f"Starts with search word: {text.startswith(word)}")
print(f"Ends with search word: {text.endswith(word)}")



