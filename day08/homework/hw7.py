# ვქმნით ცარიელ მასივს
texts = []

# მომხმარებელს 5-ჯერ ვაკრეფინებთ ტექსტს
for i in range(5):
    user_input = input("Enter text: ")
    texts.append(user_input)  # append ამატებს თითო შეყვანილს list-ში

# ვბეჭდავთ საბოლოო მასივს
print(texts)