password = input("Parol: ")

if len(password) >= 6 and not password.isdigit():
    print("Parol qabul qilindi")
else:
    print("Parol talabga javob bermaydi")
