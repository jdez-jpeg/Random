import random

roll = input('Would you like to roll the die? (Y/N)? ')

ask = 0
total_rolls = 0

while ask == 0:
    if roll.upper() == 'Y':
        times_to_roll = input('How many times would you like to roll the die? ')
        times_int = int(times_to_roll)
        for r in range(times_int):
            print(random.randint(1, 6))
            total_rolls += 1
        print(f"Total number of rolls: {total_rolls}")
        roll = input("Roll again? ")
    elif roll.upper() == 'N':
        print(f"Total number of rolls: {total_rolls}")
        ask += 1
    else:
        print('Invalid input.')
        roll = input("Roll again? ")
        