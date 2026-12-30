from collections import deque
import math
area = []
temp = []
vals = []
with open("day10new.txt", "r", encoding="utf-8") as file:
    for line in file:
        if line.strip() == "":
            area.append(temp)
            temp = []
        else:
            temp.append(line.strip())

if temp:
    area.append(temp)
directions = ((-1, 0), (1, 0), (0, -1), (0, 1))
for region in area:
	dq = deque()
	dist = {}
	


