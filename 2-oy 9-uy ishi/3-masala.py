filename = input("Fayl nomi: ")

if filename.endswith(".jpg"):
    print("Rasm fayli")
elif filename.endswith(".mp3"):
    print("Audio fayl")
else:
    print("Noma'lum fayl")
