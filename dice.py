from random import choice
from random import randint
class Dice:
    """it generates a random number of a dice roll"""
    def __init__(self, sides=6):
        self.sides = sides
    
    def roll_dice(self):
        return randint(1, self.sides)
    
dice1 = Dice()
print(dice1.roll_dice())

my_values = ['a','b','c','d','e','f','g','h','i','j', 1, 2, 3, 4, 5]

lottery_winner = [choice(my_values),choice(my_values),choice(my_values),choice(my_values)]
print(f"any ticket with these numbers or letters wins the lottery: {lottery_winner}")

my_ticket = ['a','b','c','d']
counter = 0

while True:
    lottery_winner = [choice(my_values),choice(my_values),choice(my_values),choice(my_values)]
    if lottery_winner == my_ticket:
        break
    else:
        counter += 1

print(f"you won after {counter} times the lottery was done")