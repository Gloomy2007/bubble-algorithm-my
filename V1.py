import random
import time

start_time = time.perf_counter()
scores = []
runs = 10

for run in range(runs):
    number = []
    i = 0 
    q = 300

    def loop(q):
        while True:
            inp = random.randint(1,int(q)) 
            if inp in number : 
                continue
            number.append(inp)
            if len(number)>= q:
                break

    loop(q)

    mid = len(number) // 2

    def test(k):
        number = k
        i = 0
        while number != sorted(number):
            if i == len(number) - 1:
                i = 0
            if number[i] > number[i + 1]:
                number[i], number[i + 1] = number[i + 1], number[i] 
            i = i + 1




    number_1 = number[mid:]
    number_2 = number[:mid]

    test(number_1)
    test(number_2)

    number = number_2 + number_1

    test(number)

end_time = time.perf_counter()
elapsed_time = end_time - start_time
average_score = elapsed_time / runs

print(f"That took {average_score} seconds!")