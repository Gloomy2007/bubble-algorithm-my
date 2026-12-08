import random
import time

start_time = time.perf_counter()
scores = []
runs = 10

for run in range(runs):
    number = []
    i = 0 
    q = 300

    def loop():
        while True:
            inp = random.randint(1,int(q)) 
            if inp in number : 
                continue
            number.append(inp)
            if len(number)>= q:
                break

    loop()

    mid = len(number) // 2

    number_1 = number[mid:]
    number_2 = number[:mid]

   
    i = 0
    while number_1 != sorted(number_1):
        if i == len(number_1) - 1:
            i = 0
        if number_1[i] > number_1[i + 1]:
            number_1[i], number_1[i + 1] = number_1[i + 1], number_1[i] 
        i = i + 1

    i = 0
    while number_2 != sorted(number_2):
        if i == len(number_2) - 1:
            i = 0
        if number_2[i] > number_2[i + 1]:
            number_2[i], number_2[i + 1] = number_2[i + 1], number_2[i] 
        i = i + 1

    number = number_2 + number_1

    i = 0
    while number != sorted(number):
        if i == len(number) - 1:
            i = 0
        if number[i] > number[i + 1]:
            number[i], number[i + 1] = number[i + 1], number[i] 
        i = i + 1




end_time = time.perf_counter()
elapsed_time = end_time - start_time
average_score = elapsed_time / runs

print(f"That took {average_score} seconds!")