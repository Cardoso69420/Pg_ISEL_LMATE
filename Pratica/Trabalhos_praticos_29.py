from random import seed
from random import choices
from random import randint

seed(9801)

def n(word):
    dicionary = {}
    for char in word:
        if char in dicionary:
            dicionary[char] += 1
        else:
            dicionary[char] = 1
    return dicionary


text = 'aaabccddddefabb'
e = n(text)
print(e)

aux = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'
a_1 = ''.join(choices(aux, k=randint(5000, 10000)))
a_2 = ''.join(choices(aux, k=randint(5000, 10000)))
a_3 = ''.join(choices(aux, k=randint(5000, 10000)))
a_4 = ''.join(choices(aux, k=randint(5000, 10000)))
a_5 = ''.join(choices(aux, k=randint(5000, 10000)))


print(len(n(a_5)))
print(n(a_1)['M'])
print(True if n(a_2)['c'] == max(n(a_2).values()) else False)
print(True if n(a_3)['N'] == min(n(a_3).values()) else False)
print(True if n(a_4)['g'] == n(a_4)['b'] else False)