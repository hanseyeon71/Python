import random

lottos = []
lotto_choices = []

for i in range(1, 46):
    lottos.append(i)

for j in range(1, 7):
    random.shuffle(lottos)
    lotto_choices.append(lottos.pop())

for k in lotto_choices:
    print(k, end=" ")