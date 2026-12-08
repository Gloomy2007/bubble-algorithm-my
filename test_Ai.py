import random
import time

start_time = time.perf_counter()
runs = 5
q = 300
total_sort_time = 0.0

for run in range(runs):
  # Generate a unique list of numbers from 1..q
  mylist = []
  while len(mylist) < q:
    inp = random.randint(1, q)
    if inp not in mylist:
      mylist.append(inp)

  # Time only the bubble sort
  sort_start = time.perf_counter()
  n = len(mylist)
  for i in range(n - 1):
    swapped = False
    for j in range(n - i - 1):
      if mylist[j] > mylist[j + 1]:
        mylist[j], mylist[j + 1] = mylist[j + 1], mylist[j]
        swapped = True
    if not swapped:
      break
  sort_end = time.perf_counter()
  total_sort_time += sort_end - sort_start

end_time = time.perf_counter()
average_sort_time = total_sort_time / runs

print("Last sorted list:", mylist, "...")
print(f"Average bubble sort time ({runs} runs): {average_sort_time:.6f} seconds")
print(f"Total script time: {end_time - start_time:.6f} seconds")