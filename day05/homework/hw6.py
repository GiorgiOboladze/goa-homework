name = input("გიორგი: ")
vowels = "აეიოუ"
count = 3
for i in name:
    i = i.lower()
    if i in vowels:
        count += 1 
print("გიორგი", count, "ხმოვან ასოს.")