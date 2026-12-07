from itertools import product
from collections import deque
with open("day5new.txt", "r", encoding="utf-8") as file:
    array = []
    for line in file:
        array.append([b.strip('[]') for b in line.split()])
    ##print(array[0])
    array = array[0]
results = {0}
def append_digit(val, a):
    return val*10+a

def multiply_by(val, a):
    return val*a

def divide_floor(val, a):
    return val // a
def transfer_digits(val, a, b):
    return int(str(val).replace(a,b))
def octal(val):
    return int(oct(val)[2:])
def bksp(val):
    return val//10
candidates = []
for length in (1, 2, 3):
    candidates.extend(product(array, repeat=length))
    
##print(candidates)

for candidate in candidates:
    val = 0
    
    for step in candidate:
        if step == "bksp":
            val = bksp(val)
        elif step == "oct":
            val = octal(val)
        elif "->" in step:
            a, b = step.split("->")
            val = transfer_digits(val, a, b)
        elif step.startswith("*"):
            val = multiply_by(val, int(step[1:]))
        elif step.startswith("/"):
            val = divide_floor(val, int(step[1:]))
        else:
            val = append_digit(val, int(step))
    results.add(val)
##print(sum(results))

dq = deque([0])
visited = {0}
while dq:
    temp = dq.popleft()
    if temp > 9999:
        continue
    v = multiply_by(temp, 9)
    if v <= 9999 and v not in visited:
        visited.add(v)
        dq.append(v)

    v = bksp(temp)
    if v <= 9999 and v not in visited:
        visited.add(v)
        dq.append(v)

    v = transfer_digits(temp, "1", "9")
    if v <= 9999 and v not in visited:
        visited.add(v)
        dq.append(v)

    v = append_digit(temp, 9)
    if v <= 9999 and v not in visited:
        visited.add(v)
        dq.append(v)

    v = transfer_digits(temp, "0", "6")
    if v <= 9999 and v not in visited:
        visited.add(v)
        dq.append(v)

    v = multiply_by(temp, 8)
    if v <= 9999 and v not in visited:
        visited.add(v)
        dq.append(v)

    v = append_digit(temp, 2)
    if v <= 9999 and v not in visited:
        visited.add(v)
        dq.append(v)

    v = divide_floor(temp, 3)
    if v <= 9999 and v not in visited:
        visited.add(v)
        dq.append(v)

    v = octal(temp)
    if v <= 9999 and v not in visited:
        visited.add(v)
        dq.append(v)
        
print(sum(visited))