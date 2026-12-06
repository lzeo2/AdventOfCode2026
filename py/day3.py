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
for r in range(1, dimension):
    for j in range(h-r):
        for k in range(w-r):
            if area[j][k] == '#' and area[j+r][k] == '#' and area[j+r][k+r] == '#' and area[j][k+r] == '#':
                count+=1

print(count)


cout  = 0



for x in range(141):
    for y in range(141):
        if area[x][y] == '#':
            for dx in range(1,141-x):
                for dy in range(141-y):
                    if area[x+dx][y+dy] == '#' and y+dx+dy <= 140 and area[x+dx-dy][y+dx+dy] == '#' and area[x-dy][y+dx] == '#' and x-dy >= 0:
                        cout+= 1

print(cout)