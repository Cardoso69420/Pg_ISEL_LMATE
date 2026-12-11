from random import seed
from random import choices
from random import randint

seed(7635)

def e(list):
    return len(set(list))


n = [4, 5, 7, 7, 1, 2, 3, 3]
q = e(n)

n_1 = choices(range(1000), k=randint(500, 1000))
n_2 = choices(range(1000), k=randint(500, 1000))
n_3 = choices(range(1000), k=randint(500, 1000))
n_4 = choices(range(1000), k=randint(500, 1000))
n_5 = choices(range(1000), k=randint(500, 1000))



print(e(n_1))
print(e(n_3))
print(e(n_2))
print(e(n_5))
print(e(n_4))