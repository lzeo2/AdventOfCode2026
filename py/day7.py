### ideas
### {point} is at x,y is the most important part
### create a hashmap of all such points, as {point}: x,y
### this allows further addition fro this
from collections import deque
known_coordinates = {}
visited = set()
leftover = deque()
with open("day7new.txt", "r", encoding="utf-8") as file:
    for line in file:
        text = line.strip()
        if "is at" in text:
            point, coords = line.split(" is at ")
            x, y = map(int, coords.split(","))
            known_coordinates[point] = (x,y)
        elif "from" in text: ## structure for this will be (Point1, Point2, Offsetx,Offsety)
            textarray = text.split()
            leftover.append((textarray[0], textarray[4], int(textarray[2].split(',')[0]), int(textarray[2].split(',')[1])))
            ##("m")
        else:
            ##RDSGSN is between HC and KVPKMJ
            textarray = text.split()
            leftover.append((textarray[0], textarray[3], textarray[5]))
##print(leftover)
##print(leftover)#
def solve(point): ## this returns the coords of any point you hand it 
    if point in known_coordinates:
        return known_coordinates[point]
    if point in visited:
        return None
    else: 
        visited.add(point)
        