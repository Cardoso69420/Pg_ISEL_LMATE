from random import seed
from random import choices
from random import randint

seed(2843)

def b(int_list):
    new_list = []
    for i in range(len(int_list)):
        if int_list[i] >= 0:
            new_list.append(int_list[i])
    return new_list

            


c_1 = [0, 2, 2, 2, 3, -1, -2, 2, 4, 4, -3]
u = b(c_1)


e_1 = choices(range(-1, 2), k=randint(4000, 5000))
e_2 = choices(range(-1, 2), k=randint(4000, 5000))
e_3 = choices(range(-1, 2), k=randint(4000, 5000))
e_4 = choices(range(-1, 2), k=randint(4000, 5000))
e_5 = choices(range(-1, 2), k=randint(4000, 5000))


print(b(e_5)[2317])    
print(sum(b(e_1)))     
print(b(e_4)[2414])   
print(len(b(e_3)))     
print(sum(b(e_2)))     