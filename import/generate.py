import random

coin = random.choice(["heads", "tails"])
print(coin)

print(random.randint(1, 10))

cards = ["jack", "queen", "king"]
random.shuffle(cards)
print(cards)