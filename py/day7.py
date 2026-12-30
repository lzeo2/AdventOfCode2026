### ideas
### {point} is at x,y is the most important part
### create a hashmap of all such points, as {point}: x,y
### this allows further addition fro this
from collections import deque
import z3
s = z3.Solver(); x = z3.Real('x'); s.add(x + 2 == 5); print(s.check(), s.model())

known_coordinates = {}
visited = set()
leftover = deque()
with open("day7new.txt", "r", encoding="utf-8") as file:
    for line in file:
        text = line.strip()
        if "is at" in text:
            point, coords = line.split(" is at ")
            x, y = map(int, coords.split(","))
            known_coordinates[f"{point}_x"] = (x)
            known_coordinates[f"{point}_y"] = y
        
##print(leftover)
print(leftover)
def solve(point): ## this returns the coords of any point you hand it 
    if point in known_coordinates:
        return known_coordinates[point]
    if point in visited:
        return None
    else: 
        visited.add(point)
        for rule in leftover:
            if point in rule:
                if len(rule) == 4:
                    if rule[0] == point:
                        ans = solve(rule[1])
                        if ans:
                            x,y = ans
                            known_coordinates[point] = (x+rule[2], y+rule[3])
                            visited.remove(point)
                            return x+rule[2], y+rule[3]
                    
                if len(rule) == 3:
                    if rule[0] == point:
                        ans1 = solve(rule[1])
                        ans2 = solve(rule[2])
                        if ans1 and ans2:
                            x1, y1 = ans1
                            x2, y2 = ans2
                            known_coordinates[point] = ((x1+x2)//2, (y1+y2)//2)
                            visited.remove(point)
                            return known_coordinates[point]
    visited.remove(point)                    

