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
actual = {
    '1': {'2': 0, '3': 0},
    '2': {'1': 0, '3': 0},
    '3': {'1': 0, '2': 0}
}
targets = ['1','2','3']
for target in targets:
    visited1 = set()
    dq1 = deque([(target, 0)])
    while dq1:
        idea = dq1.popleft()
        if idea[0] not in visited1 and idea[0] != '1' and idea[0] != '2' and idea[0] != '3': ## if its not visisted and the node is not 1,2,3
            for other in group[idea[0]]:
                dq1.append((other, idea[1]+1))
            visited1.add(idea[0])
        elif (idea[0] == '1' or idea[0] == '2' or idea[0] == '3') and idea[0] not in visited1:            
            actual[target][idea[0]] = idea[1] 
            visited1.add(idea[0])
            for other in group[idea[0]]:
                dq1.append((other, idea[1]+1))
print(actual)   
    