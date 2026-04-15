print("Добро пожаловать в подземелье!")
print("Ваша цель: исследовать локации, найти оружие и выжить.")

# состояние игры
game_running = True
current_room = "hall"
visited = []
skeleton_alive = True
mimic_alive = True
has_sword = False
has_torch = False

while game_running:
    
    # Главный коридор
    if current_room == "hall":
        print("\nВы в главном зале. Куда пойдёте?")
        print("1 - Налево")
        print("2 - Направо")
        print("3 - Прямо")
        print("4 - Покинуть подземелье")
        
        choice = input("Ваш выбор (1-4): ").strip()
        
        if choice == "1": current_room = "left"
        elif choice == "2": current_room = "right"
        elif choice == "3": current_room = "forward"
        elif choice == "4":
            print("Спасибо за игру! Возвращайтесь, когда будете готовы.")
            game_running = False
        else:
            print("Неверный ввод.")

    # Левая комната
    elif current_room == "left":
        if not skeleton_alive:
            print("\nСкелет уже рассыпался в прах. Путь безопасен!")
            current_room = "hall"
            continue
            
        print("\nЛевая комната. Злой скелет преграждает путь!")
        if "left" not in visited:
            visited.append("left")
            
        print("1 - Атаковать")
        print("2 - Убежать в зал")
        sub_choice = input("Ваш выбор (1/2): ").strip()
        
        if sub_choice == "1":
            if not has_sword:
                print("Скелет наносит точный удар.")
                print("ВЫ ПОГИБЛИ.")
                restart = input("Попробовать снова? (да/нет): ").strip().lower()
                if restart == "да":
                    current_room = "hall"
                    visited = []
                    skeleton_alive = True
                    mimic_alive = True
                    has_sword = False
                    has_torch = False
                    print("Новая попытка. Вы снова в главном зале.")
                    continue
                else:
                    game_running = False
            else:
                print("Вы замахиваетесь ржавым мечом! Скелет рассыпается в пыль.")
                skeleton_alive = False
                print("Победа! Теперь эта комната безопана.")
                current_room = "hall"
        elif sub_choice == "2":
            print("Вы отступаете в зал.")
            current_room = "hall"
        else:
            print("Неверный ввод.")

    # правая комната
    elif current_room == "right":
        if not mimic_alive:
            print("\nСундук уже открыт. Мимик сгорел, вы забрали сокровища!")
            current_room = "hall"
            continue
            
        print("\nПравая комната. Перед вами старый сундук. Он слегка вибрирует...")
        if "right" not in visited:
            visited.append("right")
            
        print("1 - Открыть сундук")
        print("2 - Использовать факел")
        print("3 - Уйти в зал")
        sub_choice = input("Ваш выбор (1-3): ").strip()
        
        if sub_choice == "1":
            print("Это мимик! Челюсти захлопываются...")
            print("ВЫ ПОГИБЛИ.")
            restart = input("Попробовать снова? (да/нет): ").strip().lower()
            if restart == "да":
                current_room = "hall"
                visited = []
                skeleton_alive = True
                mimic_alive = True
                has_sword = False
                has_torch = False
                print("Новая попытка. Вы снова в главном зале.")
                continue
            else:
                game_running = False
                
        elif sub_choice == "2":
            if has_torch:
                print("Вы поджигаете сундук! Мимик взвизгивает и сгорает заживо.")
                mimic_alive = False
                print("Мимик повержен! Сундук теперь безопасен и в нем вы видите сокровища!")
                current_room = "hall"
            else:
                print("У вас нет факела. Попробуйте другой вариант.")
                
        elif sub_choice == "3":
            print("Мудрое решение. Вы отступаете в зал.")
            current_room = "hall"
        else:
            print("Неверный ввод.")

    # бесконечный коридор
    elif current_room == "forward":
        print("\nДлинный коридор раздваивается.")
        if "forward" not in visited:
            visited.append("forward")
            
        print("1 - Осмотреть тупик слева")
        print("2 - Заглянуть в комнату справа")
        print("3 - Вернуться в зал")
        sub_choice = input("Куда идём? (1-3): ").strip()
        
        if sub_choice == "1":
            if "dead_end" not in visited:
                visited.append("dead_end")
                has_sword = True
                print("В тупике вы нашли ржавый, но крепкий меч! Теперь вы вооружены.")
            else:
                print("Тупик пуст. Вы уже всё забрали.")
                
        elif sub_choice == "2":
            if "orb_room" not in visited:
                visited.append("orb_room")
                has_torch = True
                print("Сфера вспыхивает и превращается в магический факел! Вы берёте его.")
            else:
                print("Комната пуста и тиха.")
                
        elif sub_choice == "3":
            print("Возвращаетесь в главный зал.")
            current_room = "hall"
        else:
            print("Неверный ввод.")

    # Условие победы
    if not skeleton_alive and not mimic_alive:
        print("\nПоздравляю! Вы одолели всех монстров и успешно прошли подземелье!")
        print("Спасибо за участие. Ваша история будет рассказана другим искателям!")
        game_running = False


print("Игра завершена. До новых встреч!")