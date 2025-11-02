# labyrinth_game/utils.py

import math

from labyrinth_game.constants import (
    EVENT_FIND_COIN,
    EVENT_PROBABILITY,
    EVENT_SCARY_NOISE,
    EVENT_TRIGGER_TRAP,
    EVENT_TYPES_COUNT,
    ROOMS,
    TRAP_DAMAGE_RANGE,
    TRAP_DEATH_THRESHOLD,
)


def pseudo_random(seed, modulo):
    """
    Генерирует псевдослучайное число на основе синуса.
    
    Args:
        seed: Целое число (например, количество шагов)
        modulo: Целое число для определения диапазона результата
        
    Returns:
        Целое число в диапазоне [0, modulo)
    """
    # Берем синус от seed, умноженного на большое число с дробной частью
    sin_value = math.sin(seed * 12.9898)
    # Умножаем на другое большое число
    large_value = sin_value * 43758.5453
    # Получаем дробную часть
    fractional_part = large_value - math.floor(large_value)
    # Умножаем на modulo и отбрасываем дробную часть
    result = int(fractional_part * modulo)
    return result


def trigger_trap(game_state):
    """
    Имитирует срабатывание ловушки с негативными последствиями.
    
    Args:
        game_state: Словарь с состоянием игры
    """
    print("Ловушка активирована! Пол стал дрожать...")
    
    # Проверяем есть ли предметы в инвентаре
    if game_state['player_inventory']:
        # Используем pseudo_random для выбора случайного предмета
        inventory_size = len(game_state['player_inventory'])
        random_index = pseudo_random(game_state['steps_taken'], inventory_size)
        lost_item = game_state['player_inventory'].pop(random_index)
        print(f"В результате падения вы потеряли: {lost_item}")
    else:
        # Инвентарь пуст проверяем на game over
        damage_roll = pseudo_random(game_state['steps_taken'], TRAP_DAMAGE_RANGE)
        if damage_roll < TRAP_DEATH_THRESHOLD:
            print("Ловушка оказалась смертельной! Вы погибли.")
            game_state['game_over'] = True
        else:
            print("Вам удалось уцелеть, но это было близко!")


def random_event(game_state):
    """
    Генерирует случайные события во время перемещения.
    
    Args:
        game_state: Словарь с состоянием игры
    """
    # Проверяем, произойдет ли событие вообще
    event_trigger = pseudo_random(game_state['steps_taken'], EVENT_PROBABILITY)
    
    if event_trigger == 0:
        # Выбираем, какое событие произойдет
        event_type = pseudo_random(game_state['steps_taken'] + 1, EVENT_TYPES_COUNT)
        
        if event_type == EVENT_FIND_COIN:
            # Сценарий 1: Находка
            print("\nВы заметили что-то блестящее на полу...")
            print("Это монета! Вы подобрали её.")
            current_room_name = game_state['current_room']
            ROOMS[current_room_name]['items'].append('coin')
        
        elif event_type == EVENT_SCARY_NOISE:
            # Сценарий 2: Испуг
            print("\nВы слышите тревожный шорох в темноте...")
            if 'sword' in game_state['player_inventory']:
                print("Вы быстро выхватываете меч и отпугиваете существо!")
            else:
                print("Что-то пробежало мимо вас в темноте.")
        
        elif event_type == EVENT_TRIGGER_TRAP:
            # Сценарий 3: Срабатывание ловушки
            is_trap_room = game_state['current_room'] == 'trap_room'
            has_no_torch = 'torch' not in game_state['player_inventory']
            if is_trap_room and has_no_torch:
                print("\nВ темноте вы случайно наступаете на нажимную плиту!")
                trigger_trap(game_state)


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
    
    # Определяем альтернативные ответы для разных комнат
    acceptable_answers = [correct_answer.lower()]
    
    if current_room_name == 'hall':
        # Для ответа 10 принимаем также десять
        acceptable_answers.extend(['10', 'десять'])
    elif current_room_name == 'dungeon':
        # Для ответа 7 принимаем также семь
        acceptable_answers.extend(['7', 'семь'])
    
    # Сравниваем с правильными ответами
    if user_answer in acceptable_answers:
        print("Верно! Вы решили загадку!")
        # Убираем загадку из комнаты
        room['puzzle'] = None
        
        # Награда зависит от комнаты
        if current_room_name == 'hall':
            print("За решение загадки вы получаете treasure_key!")
            game_state['player_inventory'].append('treasure_key')
        elif current_room_name == 'trap_room':
            print("Плиты перестали двигаться. Теперь здесь безопаснее.")
        elif current_room_name == 'library':
            print("Свиток светится и исчезает. Вы получаете ancient_scroll!")
            game_state['player_inventory'].append('ancient_scroll')
        elif current_room_name == 'dungeon':
            print("Стены перестали давить. Вы получаете freedom_token!")
            game_state['player_inventory'].append('freedom_token')
        elif current_room_name == 'secret_chamber':
            print("Руны вспыхивают. Вы получаете magic_crystal!")
            game_state['player_inventory'].append('magic_crystal')
        else:
            print("За решение загадки вы чувствуете себя умнее!")
    else:
        print("Неверно. Попробуйте снова.")
        # Если неверный ответ в trap_room, активируем ловушку
        if current_room_name == 'trap_room':
            print("Плиты начинают двигаться!")
            trigger_trap(game_state)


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


def show_help(commands):
    """
    Отображает справку по доступным командам.
    
    Args:
        commands: Словарь с командами и их описаниями
    """
    print("\nДоступные команды:")
    for command, description in commands.items():
        print(f"  {command:<16} - {description}")
