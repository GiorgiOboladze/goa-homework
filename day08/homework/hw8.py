lst = []
lst.append(1)
print(lst)  # [1]

lst.append(2)
lst.append(3)
print(lst)  # [1, 2, 3]

lst.append([4,5])   # შეუძლია დამატება ნებისმიერი ობიექტის
print(lst)  # [1, 2, 3, [4, 5]]

# Append ფუნქციით დამატებული ობიექტი ინდივიდუალურ ერთელემენტად ითვლება
lst = [1,2]
lst.append([3,4])
print(lst)  # [1, 2, [3, 4]]

# სათანადო გამოყენება ცარიელ list-ში ღირებულებების აგებისთვის
names = []
names.append("Ana")
names.append("Giorgi")
print(names)  # ['Ana', 'Giorgi']