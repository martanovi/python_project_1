# labyrinth_game/player_actions.py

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

