name = input("გიორგი: ")
vowels = "აეიოუ"
count = 3
for s in name:
    s = s.lower()
    if s in vowels:
        count += 1 
print("გიორგი", count, "ხმოვან ასოს.")