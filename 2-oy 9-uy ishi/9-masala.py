text = input("Matn: ")

if all(character in " \n\t" for character in text):
    print("Matn bo'sh")
else:
    print(text.strip())
