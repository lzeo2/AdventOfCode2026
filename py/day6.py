from collections import defaultdict
from collections import deque
group = defaultdict(set)

with open("day6new.txt", "r", encoding="utf-8") as file:
    for line in file:
        left, right = line.strip().split('-')
        neighbours = right.split(',')
        print(left, neighbours)
        for neighbour in neighbours:
            group[neighbour].add(left)    
            group[left].add(neighbour)
            
print(group)

group_of_corners = []
max_node = 0 
for node in group:
    if len(group[node]) == 2:
        group_of_corners.append(node)
    max_node = max(int(node), max_node)
        

print(group_of_corners)
print(len(group)) ## this is 41


## BFS- > first make a deque
## ID, Distance -> key
list_candidates = [set() for _ in range(4)]

for corner in group_of_corners:
    visited = set()
    dq = deque([(corner, 0)])
    cornerupto = group_of_corners.index(corner)
    while dq:
        temporary = dq.popleft()
        if temporary[0] not in visited and temporary[1] != 40:
            for neighbour in group[temporary[0]]:
                dq.append((neighbour, temporary[1]+1))
            visited.add(temporary[0])
        elif temporary[1] == 40 and temporary[0] not in visited:
            list_candidates[cornerupto].add(temporary[0])
            visited.add(temporary[0])
candidate = set.intersection(*list_candidates)
print(candidate)

## ideas for part 2i ]
## after collectuing all this data, find 2026 first
## then do bfs to find ids 1,2,3, and the distance
## after so it should be possible tyo mathch them up
# 
# 
# ok first lets investigate the manhattan distnace of 3 points and the shrotest distance
# 
manhattan_distance = [47,14,51] # 1->2, 1->3, 2->3
# now use bfs to take the shortest distance between the three

targets = ['1','2','3']
def dist_between(targets):
    actual = {t: {other: 0 for other in targets if other != t} for t in targets}

    for target in targets:
        visited1 = set()
        dq1 = deque([(target, 0)])
        while dq1:
            idea = dq1.popleft()
            if idea[0] not in visited1 and idea[0] not in targets: ## if its not visisted and the node is not 1,2,3
                for other in group[idea[0]]:
                    dq1.append((other, idea[1]+1))
                visited1.add(idea[0])
            elif idea[0] in targets and idea[0] not in visited1:            
                actual[target][idea[0]] = idea[1] 
                visited1.add(idea[0])
                for other in group[idea[0]]:
                    dq1.append((other, idea[1]+1))
                    
    return actual
print(dist_between(['1','2026','2','3']))
## since manhattan distance = grid distance on this
## do grid distacne on 2026 -> 1,2,3
## if we can find the grid distance between them 
## it should be possible to find a coordinate that matches the distancs to all of them
## ok we can do it i thik
## basically by finding all points manhtaan distance of 8 from 2, 39 from 2026 and 43 from 2026 its poossible
def manhattan_distance(p1, p2):
  return sum(abs(a - b) for a, b in zip(p1, p2))


x1, y1 = 47,30
x2, y2 = 29,59
x3, y3 = 56,35

candidates = set()

for x in range(min(x1, x2, x3), max(x1, x2, x3) + 1):
    for y in range(min(y1, y2, y3), max(y1, y2, y3) + 1):
        if manhattan_distance((x,y),(x1,y1)) == 39 and manhattan_distance((x,y),(x2,y2)) == 8 and manhattan_distance((x,y),(x3,y3)) == 43:
            candidates.add((x,y))
print(candidates)