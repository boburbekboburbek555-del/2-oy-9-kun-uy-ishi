phone = input("Telefon raqami: ")

if phone.startswith("+998") and phone[4:].isdigit():
    print("Telefon raqami to'g'ri")
else:
    print("Telefon raqami noto'g'ri")
