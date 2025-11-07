password = "12345"
guess = input("12345: ")
while guess != password:
    print(" არასწორი პაროლი, სცადეთ თავიდან!")
    guess = input("შეიყვანეთ პაროლი კიდევ ერთხელ: ")
    print("✅ სწორია! მოგესალმებით სისტემაში.")