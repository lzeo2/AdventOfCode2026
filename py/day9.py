area = []
with open("day9new.txt", "r", encoding="utf-8") as file:
    for line in file:
        area.append(list(line.strip()))
        
print(area)
print("b")
print(area[0][0])
while leftpossible:
    leftpossible = False

    for x in len(area):
        for y in range(len(area[0])):
            if area[x][y] == '.':
                