import random

rand_list = []
while len(rand_list) < 10:
	rand_num = random.random(1, 20)
	if rand_num not in rand_list:
		rand_list.append(rand_num)
print(rand_list)

for item in rand_list:
	if item <= 10:
		list_comprehension_below_10.append(item)
print(list_comprehension_below_10)