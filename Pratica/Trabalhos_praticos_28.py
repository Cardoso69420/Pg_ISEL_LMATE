from random import seed
from random import randint
from random import choice
from math import isclose

seed(2635)

def a(price, payments):
    tolerance = 1e-10
    total = 0
    for p in payments:
        total += p
    if isclose(price, total, rel_tol=tolerance):
        return True
    else:
        return False


print(a(3.30, [1.10, 2.20]))
print(a(3.30, [1.10, 2.10]))
print(a(0.60, [0.10, 0.20, 0.30]))

def add_random_purchases(prices, payments_lists):
    for n in range(1000):
        total_cents = 0
        payments = []
        for ii in range(randint(2, 4)):
            cents = randint(1, 9999)
            total_cents = total_cents + cents
            payments.append(cents / 100)
        missing_cents = choice([0, randint(1, 500)])
        prices.append((total_cents + missing_cents) / 100)
        payments_lists.append(payments)

y_1 = []
r_1 = []
add_random_purchases(y_1, r_1)
y_2 = []
r_2 = []
add_random_purchases(y_2, r_2)
y_3 = []
r_3 = []
add_random_purchases(y_3, r_3)
y_4 = []
r_4 = []
add_random_purchases(y_4, r_4)
y_5 = []
r_5 = []
add_random_purchases(y_5, r_5)


def test_a(price, payments):
    count = 0
    for i in range(len(price)):
        if a(price[i], payments[i]):
            count += 1
    return count

print(test_a(y_5, r_5))
print(test_a(y_4, r_4))
print(test_a(y_3, r_3))
print(test_a(y_2, r_2))
print(test_a(y_1, r_1))
