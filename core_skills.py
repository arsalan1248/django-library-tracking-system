import random
rand_list = []
for i in range(10):
    rand_list.append(random.randrange(1,20))
print(rand_list)

list_comprehension_below_10 = [i for i in rand_list if i < 10]
print(list_comprehension_below_10)

# list_comprehension_below_10 =