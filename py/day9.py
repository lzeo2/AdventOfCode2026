area = []
with open("day9new.txt", "r", encoding="utf-8") as file:
    for line in file:
        area.append(list(line.strip()))
        
print(area)
print("b")
print(area[0][0])
stillpossible = True
connects_right = ['-', 'F', 'L']
connects_left = ['-', '7', 'J']
connects_bottom = ['|', 'F', '7']
connects_top = ['|', 'L', 'J']
all_pipes = ['|', '-', 'F', '7', 'L', 'J']
base_times = {
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13,
    '.': 0,
    '#': 0
}

while stillpossible:
    stillpossible = False
    connects_to_top = False
    connects_to_bottom = False
    connects_to_left = False
    connects_to_right = False 
    for y in range(len(area)):
        for x in range(len(area[0])):
            count = 0 
            if area[y][x] == '.':
                connects_to_top = False
                connects_to_bottom = False
                connects_to_left = False
                connects_to_right = False 
                blocked_top = False
                blocked_bottom = False
                blocked_left = False
                blocked_right = False
                possible_count = 0
                
                if y > 0 and area[y-1][x] in connects_bottom: ##above 
                    ## above square can connect to it
                    connects_to_top = True
                    
                if y < len(area) -1 and area[y+1][x] in connects_top:## below
                    connects_to_bottom = True
                if x > 0 and area[y][x-1] in connects_right: ## left
                    connects_to_left = True
                if x < len(area[0]) - 1 and area[y][x+1] in connects_left: ##rite
                    connects_to_right = True
                    
                if y == 0 or (area[y-1][x] not in connects_bottom and area[y-1][x] != '.'):
                    blocked_top = True
                if y == len(area) - 1 or (area[y+1][x] not in connects_top and area[y+1][x] != '.'):
                    blocked_bottom = True
                if x == 0 or (area[y][x-1] not in connects_right and area[y][x-1] != '.'):
                    blocked_left = True
                if x == len(area[0]) - 1 or (area[y][x+1] not in connects_left and area[y][x+1] != '.'):
                    blocked_right = True

                if blocked_bottom + blocked_left + blocked_right + blocked_top == 2:
                    connects_to_bottom = not blocked_bottom
                    connects_to_left = not blocked_left
                    connects_to_right = not blocked_right
                    connects_to_top = not blocked_top
                count = connects_to_right+connects_to_left+connects_to_top+connects_to_bottom
                if count == 2:
                    if connects_to_top and connects_to_bottom:
                        area[y][x] = '|'
                    elif connects_to_left and connects_to_right:
                        area[y][x] = '-'
                    elif connects_to_bottom and connects_to_right:
                        area[y][x] = 'F'
                    elif connects_to_bottom and connects_to_left:
                        area[y][x] = '7'
                    elif connects_to_top and connects_to_right:
                        area[y][x] = 'L'
                    elif connects_to_top and connects_to_left:
                        area[y][x] = 'J'
                
                    stillpossible = True
print(area)
tim = 0
for y in range(len(area)):
    for x in range(len(area[0])):
        state = area[y][x]
        base_num = base_times[state]
        temp = base_num*(y+1+1000*x)
        tim += temp
print(tim)