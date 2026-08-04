import random
import time
import pyautogui

# Configure os botoes conforme seu cliente.

str cure_button = 'f4';
str eat_button = 'f7';
str mana_button = 'f5';

while True:
    # Define um periodo aleatorio para curar.
    random_cure_time = random.randint(15, 35)
    print(f"Waiting for {random_cure_time} seconds before trying to cure...")
    time.sleep(random_cure_time)
    print("Curing player...")
    pyautogui.press(cure_button)
    
    random_eat_time = random.randint(5, 10)
    print(f"Waiting for {random_eat_time} seconds before eating...")
    time.sleep(random_eat_time)
    print("Eating food...")
    pyautogui.press(eat_button)

    random_mana_time = random.randint(1,3)
    print(f"Using mana spell in {random_mana_time} seconds.")
    time.sleep(random_mana_time)
    print("Spending mana...")
    pyautogui.press(mana_button)