from random import seed
from random import choices
from random import randint
from random import sample

seed(1641)

def w(list):
    total = len(list)
    negatives = 0
    sum_positives = 0
    positives = 0
    for grade in list:
        if grade < 50:
            negatives = negatives + 1
        else:
            sum_positives = sum_positives + grade
            positives = positives + 1
    percentage = negatives / total * 100
    media = sum_positives / positives
    return (percentage, media)

h = [45, 40, 40, 50, 60, 70]
u = w(h)
print(u)

def aux():
    aux_1 = randint(1, 90)
    aux_2 = randint(aux_1, 100)
    aux_3 = sample([1, 10, 100], 3)
    aux_4 = [aux_3[0]]*aux_1
    aux_5 = [aux_3[1]]*(aux_2-aux_1)
    aux_6 = [aux_3[2]]*(101-aux_2)
    return aux_4 + aux_5 + aux_6

h_1 = choices(range(101), weights=aux(), k=randint(500, 1500))
h_2 = choices(range(101), weights=aux(), k=randint(500, 1500))
h_3 = choices(range(101), weights=aux(), k=randint(500, 1500))
h_4 = choices(range(101), weights=aux(), k=randint(500, 1500))
h_5 = choices(range(101), weights=aux(), k=randint(500, 1500))

print('só para verificação dos valores pseudoaleatórios gerados')
print(h_5[0])
print(h_5[1])
print(h_5[498])
print(h_5[499])

# Respostas
print(round(w(h_3)[0]))
print(round(w(h_1)[1]))
print(round(w(h_4)[0]))
print(round(w(h_2)[1]))
print(round(w(h_5)[0]))
