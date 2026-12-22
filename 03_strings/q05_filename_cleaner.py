text = input("Enter filename: ")

print(f"Original filename: {text}")

cleaned_text = (
    text.strip()                 # Remove surrounding whitespace
        .lower()                 # Convert to lowercase
        .removeprefix("temp_")    # Remove prefix
        .removesuffix(".pdf")     # Remove existing extension
        .replace(" ", "_")       # Replace spaces with underscores
)

cleaned_text += ".pdf"           # Add extension

print(f"Cleaned filename: {cleaned_text}")