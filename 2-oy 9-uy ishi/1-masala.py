name = input("Ism: ")

if name and not name[0].isupper():
    name = name.capitalize()

print(f"Salom, {name}!")
