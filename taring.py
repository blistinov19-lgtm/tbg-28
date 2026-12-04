from random import *

kogus = int(input("Sisesta täringute arv: "))

tulemused = []
i = 0

while i < kogus:
    vise = randint(1, 6)
    tulemused.append(vise)
    print(vise)
    i += 1

print(f"Täringute summa on: {sum(tulemused)}")