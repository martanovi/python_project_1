# labyrinth_game/utils.py

from labyrinth_game.constants import ROOMS


def describe_current_room(game_state):
    """
    Описывает текущую комнату игрока.
    
    Args:
        game_state: Словарь с состоянием игры
    """
    current_room_name = game_state['current_room']
    room = ROOMS[current_room_name]
    
    # Название комнаты в верхнем регистре
    print(f"\n== {current_room_name.upper().replace('_', ' ')} ==")
    
    # Описание комнаты
    print(room['description'])
    
    # Список видимых предметов
    if room['items']:
        print("\nЗаметные предметы:")
        for item in room['items']:
            print(f"  - {item}")
    
    # Доступные выходы
    print("\nВыходы:", ", ".join(room['exits'].keys()))
    
    # Сообщение о наличии загадки
    if room['puzzle']:
        print("\nКажется, здесь есть загадка (используйте команду solve).")
    
    print()


def solve_puzzle(game_state):
    """
    Решает загадку в текущей комнате.
    
    Args:
        game_state: Словарь с состоянием игры
    """
    from labyrinth_game.player_actions import get_input
    
    current_room_name = game_state['current_room']
    room = ROOMS[current_room_name]
    
    # Проверяем, есть ли загадка в комнате
    if not room['puzzle']:
        print("Загадок здесь нет.")
        return
    
    # Специальная обработка для комнаты с сокровищами
    if current_room_name == 'treasure_room':
        attempt_open_treasure(game_state)
        return
    
    question, correct_answer = room['puzzle']
    
    # Выводим вопрос
    print(f"\n{question}")
    
    # Получаем ответ от пользователя
    user_answer = get_input("Ваш ответ: ").lower().strip()
    
    # Сравниваем с правильным ответом
    if user_answer == correct_answer.lower():
        print("Верно! Вы решили загадку!")
        # Убираем загадку из комнаты
        room['puzzle'] = None
        # Добавляем награду
        print("За решение загадки вы получаете treasure_key!")
        game_state['player_inventory'].append('treasure_key')
    else:
        print("Неверно. Попробуйте снова.")


def attempt_open_treasure(game_state):
    """
    Пытается открыть сундук с сокровищами.
    
    Args:
        game_state: Словарь с состоянием игры
    """
    from labyrinth_game.player_actions import get_input
    
    current_room_name = game_state['current_room']
    
    # Проверяем, что мы в комнате с сокровищами
    if current_room_name != 'treasure_room':
        print("Здесь нет сундука с сокровищами.")
        return
    
    room = ROOMS[current_room_name]
    
    # Проверяем, есть ли сундук в комнате
    if 'treasure_chest' not in room['items']:
        print("Сундук уже открыт!")
        return
    
    # Сценарий 1: проверка ключа
    if 'treasure_key' in game_state['player_inventory']:
        print("Вы применяете ключ, и замок щёлкает. Сундук открыт!")
        room['items'].remove('treasure_chest')
        print("\nВ сундуке сокровище! Вы победили!")
        print(f"Игра завершена за {game_state['steps_taken']} шагов.")
        game_state['game_over'] = True
        return
    
    # Сценарий 2: попытка взлома кодом
    print("Сундук заперт. Вам нужен ключ или код для открытия.")
    choice = get_input("Ввести код? (да/нет): ").lower().strip()
    
    if choice == 'да' or choice == 'yes':
        code = get_input("Введите код: ").strip()
        
        # Получаем правильный ответ из загадки
        if room['puzzle']:
            _, correct_answer = room['puzzle']
            
            if code == correct_answer:
                print("Код верный! Замок открывается.")
                room['items'].remove('treasure_chest')
                print("\nВ сундуке сокровище! Вы победили!")
                print(f"Игра завершена за {game_state['steps_taken']} шагов.")
                game_state['game_over'] = True
            else:
                print("Неверный код. Сундук остается запертым.")
    else:
        print("Вы отступаете от сундука.")


def show_help():
    print("\nДоступные команды:")
    print("  go <direction>  - перейти в направлении (north/south/east/west)")
    print("  look            - осмотреть текущую комнату")
    print("  take <item>     - поднять предмет")
    print("  use <item>      - использовать предмет из инвентаря")
    print("  inventory       - показать инвентарь")
    print("  solve           - попытаться решить загадку в комнате")
    print("  quit            - выйти из игры")
    print("  help            - показать это сообщение")
