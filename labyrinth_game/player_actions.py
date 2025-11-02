# labyrinth_game/player_actions.py

from labyrinth_game.constants import ROOMS
from labyrinth_game.utils import describe_current_room, random_event


def get_input(prompt="> "):
    """
    Получает ввод от пользователя с обработкой ошибок.
    
    Args:
        prompt: Текст перед вводом
        
    Returns:
        Введенная пользователем строка или "quit" при прерывании
    """
    try:
        user_input = input(prompt).strip()
        return user_input
    except (KeyboardInterrupt, EOFError):
        print("\nВыход из игры.")
        return "quit"


def show_inventory(game_state):
    """
    Отображает инвентарь игрока.
    
    Args:
        game_state: Словарь с состоянием игры
    """
    print("\n=== ИНВЕНТАРЬ ===")
    if game_state['player_inventory']:
        print("У вас есть:")
        for item in game_state['player_inventory']:
            print(f"  - {item}")
    else:
        print("Ваш инвентарь пуст.")
    print()


def move_player(game_state, direction):
    """
    Перемещает игрока в указанном направлении.
    
    Args:
        game_state: Словарь с состоянием игры
        direction: Направление движения (north, south, east, west)
    """
    current_room_name = game_state['current_room']
    current_room = ROOMS[current_room_name]
    
    # Проверяем, существует ли выход в этом направлении
    if direction in current_room['exits']:
        next_room = current_room['exits'][direction]
        
        # Проверяем, если переходим в treasure_room
        if next_room == 'treasure_room':
            if 'rusty_key' in game_state['player_inventory']:
                print(
                    "Вы используете найденный ключ, чтобы открыть "
                    "путь в комнату сокровищ."
                )
            else:
                print("Дверь заперта. Нужен ключ, чтобы пройти дальше.")
                return
        
        # Обновляем текущую комнату
        game_state['current_room'] = next_room
        # Увеличиваем счетчик шагов
        game_state['steps_taken'] += 1
        # Выводим описание новой комнаты
        describe_current_room(game_state)
        # Запускаем случайное событие
        random_event(game_state)
    else:
        print("Нельзя пойти в этом направлении.")


def take_item(game_state, item_name):
    """
    Подбирает предмет из текущей комнаты.
    
    Args:
        game_state: Словарь с состоянием игры
        item_name: Название предмета для взятия
    """
    # Специальная проверка для сундука с сокровищами
    if item_name == 'treasure_chest':
        print("Вы не можете поднять сундук, он слишком тяжелый.")
        return
    
    current_room_name = game_state['current_room']
    current_room = ROOMS[current_room_name]
    
    # Проверяем, есть ли предмет в комнате
    if item_name in current_room['items']:
        # Добавляем в инвентарь игрока
        game_state['player_inventory'].append(item_name)
        # Удаляем из списка предметов комнаты
        current_room['items'].remove(item_name)
        # Сообщаем игроку
        print(f"Вы подняли: {item_name}")
    else:
        print("Такого предмета здесь нет.")


def use_item(game_state, item_name):
    """
    Использует предмет из инвентаря игрока.
    
    Args:
        game_state: Словарь с состоянием игры
        item_name: Название предмета для использования
    """
    # Проверяем наличие предмета в инвентаре
    if item_name not in game_state['player_inventory']:
        print("У вас нет такого предмета.")
        return
    
    # Выполняем уникальное действие для каждого предмета
    if item_name == 'torch':
        print("Вы зажигаете факел. Стало намного светлее!")
    elif item_name == 'sword':
        print("Вы крепко сжимаете меч. Вы чувствуете уверенность!")
    elif item_name == 'bronze_box':
        print("Вы открываете бронзовую шкатулку...")
        if 'rusty_key' not in game_state['player_inventory']:
            print("Внутри вы находите ржавый ключ!")
            game_state['player_inventory'].append('rusty_key')
        else:
            print("Шкатулка пуста.")
    else:
        print(f"Вы не знаете, как использовать {item_name}.")
