from random import seed
from random import choices
from random import randint

seed(1938)

def print_matrix(a_matrix):
    for line in a_matrix:
        print(line)

a_1 = [
    [1, 2],
    [3, 4]
]

a_2 = [
    [1, 2, 3],
    [4, 5, 6],
    [1, 2, 3]
]

a_3 = [
    [1, 2, 10, 3],
    [4, 5, 10, 6]
]

def i(matrix):
    return matrix[0][0] + matrix[0][-1] + matrix[-1][0] + matrix[-1][-1]

corners_1 = i(a_1)
corners_2 = i(a_2)
corners_3 = i(a_3)


def get_random_matrix():
    n_lines = randint(100, 200)
    n_columns = randint(100, 200)
    lines = []
    for n in range(n_lines):
        lines.append(choices(range(-100, 100), k=n_columns))
    return lines

q_1 = get_random_matrix()
q_2 = get_random_matrix()
q_3 = get_random_matrix()
q_4 = get_random_matrix()
q_5 = get_random_matrix()

print(i(q_2))
print(i(q_3))
print(i(q_4))
print(i(q_5))
print(i(q_1))

