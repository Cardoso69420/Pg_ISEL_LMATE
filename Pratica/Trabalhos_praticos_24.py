from random import seed
from random import randint
from random import random

seed(8331)

def z(lista):
    resultado = ''
    for numero in lista:
        resultado = resultado + '[' + format(numero, '07.3f') + ']'
    return resultado

numbers_list = [0.1, 1.5, 15, 101.00001, 99.9]
result = z(numbers_list)
print(result)

p_1 = [random()*randint(1,999) for x in range(randint(4000,5000))]
p_2 = [random()*randint(1,999) for x in range(randint(4000,5000))]
p_3 = [random()*randint(1,999) for x in range(randint(4000,5000))]
p_4 = [random()*randint(1,999) for x in range(randint(4000,5000))]
p_5 = [random()*randint(1,999) for x in range(randint(4000,5000))]

print('só para verificação dos valores pseudoaleatórios gerados')
print(p_1[0])
print(p_2[0])
print(p_3[-1])
print(p_4[-1])
print(p_5[-1])

# Respostas
print('1.1', z(p_4).count('8'), '-> afirmação: 2175')
print('1.2', z(p_1).count('6'), '-> afirmação: 2499')
print('1.3', z(p_2).count('7'), '-> afirmação: 2329')
print('1.4', z(p_3).count('5'), '-> afirmação: 2365')
print('1.5', z(p_5).count('3'), '-> afirmação: 2595')
