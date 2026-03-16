# Программа Кондитерская

# Словарь продукции
products = {
    "торт": ["шоколад, мука, сахар, яйца", 500, 1000],
    "пирожное": ["мука, сахар, масло, крем", 200, 500],
    "маффин": ["мука, яйца, масло, ягоды", 150, 300],
    "хмельные витамины": ["квас, сахар, дрожжи", 50, 2000],
    "крабовые палочки": ["крабовое мясо, крахмал", 300, 400],
    "хлеб": ["мука, вода, дрожжи, соль", 100, 1000]
}

# Основное меню
while True:
    print("\n Добро пожаловать в Кондитерскую")
    print("1. Просмотр описания")
    print("2. Просмотр цены")
    print("3. Просмотр количества")
    print("4. Вся информация")
    print("5. Покупка")
    print("6. До свидания")
    
    choice = input("Выберите пункт меню (1-6): ")
    
    if choice == "1":
        print("\nОписание продукции:")
        for name, info in products.items():
            print(f"{name} – состав: {info[0]}")
    
    elif choice == "2":
        print("\nЦены продукции (за 100гр):")
        for name, info in products.items():
            print(f"{name} – {info[1]} руб.")
    
    elif choice == "3":
        print("\nКоличество продукции (в граммах):")
        for name, info in products.items():
            print(f"{name} – {info[2]} гр.")
    
    elif choice == "4":
        print("\nВся информация о продукции:")
        for name, info in products.items():
            print(f"{name} – состав: {info[0]}, цена: {info[1]} руб./100гр, количество: {info[2]} гр.")
    
    elif choice == "5":
        total_cost = 0
        while True:
            print("\nДля выхода введите 'out'")
            product_name = input("Введите название продукции для покупки: ").lower()
            if product_name == 'out':
                break
            if product_name not in products:
                print("Такого продукта нет!")
                continue
            
            try:
                amount = int(input(f"Сколько грамм {product_name} хотите купить? "))
            except ValueError:
                print("Введите число!")
                continue
            
            if amount > products[product_name][2]:
                print(f"Извините, такого количества нет. Доступно {products[product_name][2]} гр.")
                continue
            
            # Рассчёт стоимости
            price_per_100g = products[product_name][1]
            cost = price_per_100g * amount / 100
            total_cost += cost
            
            # Обновляем количество
            products[product_name][2] -= amount
            print(f"Вы купили {amount} гр {product_name} за {cost} руб.")
        
        print(f"\nИтоговая стоимость всех покупок: {total_cost} руб.")
        print("Остатки продукции:")
        for name, info in products.items():
            print(f"{name} – {info[2]} гр.")
    
    elif choice == "6":
        print("До свидания!")
        break
    
    else:
        print("Некорректный выбор. Введите 1-6.")