last_name = input("Введите вашу фамилию: ").strip()
first_name = input("Введите ваше имя: ").strip()
middle_name = input("Введите ваше отчество: ").strip()

print(f"Здравствуйте, {first_name}!")

products = []
products.append(input("Введите первый товар: ").strip())
products.append(input("Введите второй товар: ").strip())
products.append(input("Введите третий товар: ").strip())

print("Ваш список:", products)
print("Товаров в списке:", len(products))

products.append("стакан")
print("Список после добавления подарка:", products)

products.sort(key=str.lower)
print("Отсортированный список:", products)

initials = first_name[:1].upper() + "." + middle_name[:1].upper() + "."
print(f"До свидания, {initials} {last_name}!")
