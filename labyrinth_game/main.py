#!/usr/bin/env python

from labyrinth_game.player_actions import get_input
from labyrinth_game.utils import describe_current_room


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
        
        # Обработка команды quit
        if command.lower() == "quit":
            print("Спасибо за игру!")
            game_state['game_over'] = True
        else:
            # Здесь обрабатываются остальные команды
            print(f"Команда '{command}' пока не реализована.")


if __name__ == "__main__":
    main()
