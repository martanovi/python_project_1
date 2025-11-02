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

