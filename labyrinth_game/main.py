#!/usr/bin/env python

from labyrinth_game.player_actions import get_input, move_player, take_item, show_inventory, use_item
from labyrinth_game.utils import describe_current_room, solve_puzzle, show_help


def process_command(game_state, command):
    """
    Обрабатывает команду, введенную пользователем.
    
    Args:
        game_state: Словарь с состоянием игры
        command: Строка команды от пользователя
    """
    # Разделяем команду на части
    parts = command.lower().strip().split(maxsplit=1)
    if not parts:
        return
    action = parts[0]
    argument = parts[1] if len(parts) > 1 else None
    
    match action:
        case "look":
            describe_current_room(game_state)
        
        case "use":
            if argument:
                use_item(game_state, argument)
            else:
                print("Укажите, что хотите использовать.")
        
        case "go":
            if argument:
                move_player(game_state, argument)
            else:
                print("Укажите направление: north, south, east, west")
        
        case "take":
            if argument:
                take_item(game_state, argument)
            else:
                print("Укажите, что хотите взять.")
        
        case "inventory":
            show_inventory(game_state)
        
        case "solve":
            solve_puzzle(game_state)
        
        case "quit" | "exit":
            print("Спасибо за игру!")
            game_state['game_over'] = True
        
        case "help":
            show_help()
        
        case _:
            print(f"Неизвестная команда: '{action}'. Введите 'help' для списка команд.")


def main():
    """Entry point for the labyrinth game."""
    
    # Инициализация состояния игры
    game_state = {
        'player_inventory': [],  # Инвентарь игрока
        'current_room': 'entrance',  # Текущая комната
        'game_over': False,  # Значения окончания игры
        'steps_taken': 0  # Количество шагов
    }
    
    # Приветственное сообщение
    print("\n" + "="*50)
    print("Добро пожаловать в Лабиринт сокровищ!")
    print("="*50)
    
    # Описание стартовой комнаты
    describe_current_room(game_state)
    
    # Основной игровой цикл
    while not game_state['game_over']:
        command = get_input("> ")
        process_command(game_state, command)


if __name__ == "__main__":
    main()
