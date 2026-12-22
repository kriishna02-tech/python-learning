text =input("enter string :")

print(f"First 6 characters: {text[0:6]}")
print(f"last 6 characters: {text[-6:]}")
print(f"Without first and last character: {text[1:len(text)-1]}")
print(f"Alternate characters:  {text[::2]}")
print(f"Reversed string:  {text[::-1]}")
