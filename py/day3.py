area = []
with open("day3new.txt", "r", encoding="utf-8") as file:
    for line in file:
        area.append(list(line.strip()))

h = len(area)
w = len(area[0])
dimension = min(h, w)
print(dimension)
count = 0 

# from this we know there are 141 possible sizes, from 1-141
for i in range(1, dimension+1):
    