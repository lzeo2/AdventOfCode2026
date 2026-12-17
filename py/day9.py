import sys
from collections import deque

def has_premature_loop(grid):
	count =  sum(row.count('#') for row in grid)
	lookup = deque()
	current_pipes = len(grid)*len(grid[0]) - count
	visited = set()
	for y in range(len(grid)):
		for x in range(len(grid[0])):
			Hit_dot = False
			if (y, x) not in visited and grid[y][x] != '.' and grid[y][x] != '#':
				visited.add((y,x))
				lookup.append((y,x))
				steps = 1
				### find the first valid pipe
				while lookup:
					cy, cx = lookup.pop()
					for dy, dx, myside, __ in directions:
						ny = dy+cy
						nx = dx+cx
						if grid[cy][cx] in myside:
							if grid[ny][nx] == '.':
								## figure this out
								Hit_dot = True
							elif grid[ny][nx] != '#' and (ny, nx) not in visited:
								visited.add((ny, nx))
								lookup.append((ny, nx))
								steps += 1
				if not Hit_dot and steps < current_pipes:
					return True
	return False

area = []
with open("day9new.txt", "r", encoding="utf-8") as file:
    for line in file:
        area.append(list(line.strip()))
        
##print(area)
##print("b")
##print(area[0][0])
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

def deduce(grid):
    stillpossible = True
    while stillpossible:
        stillpossible = False
        for y in range(len(grid)):
            for x in range(len(grid[0])):
                if grid[y][x] == '.':
                    connects_to_top = False
                    connects_to_bottom = False
                    connects_to_left = False
                    connects_to_right = False
                    blocked_top = False
                    blocked_bottom = False
                    blocked_left = False
                    blocked_right = False

                    if y > 0 and grid[y-1][x] in connects_bottom:
                        connects_to_top = True
                    if y < len(grid) - 1 and grid[y+1][x] in connects_top:
                        connects_to_bottom = True
                    if x > 0 and grid[y][x-1] in connects_right:
                        connects_to_left = True
                    if x < len(grid[0]) - 1 and grid[y][x+1] in connects_left:
                        connects_to_right = True

                    if y == 0 or (grid[y-1][x] not in connects_bottom and grid[y-1][x] != '.'):
                        blocked_top = True
                    if y == len(grid) - 1 or (grid[y+1][x] not in connects_top and grid[y+1][x] != '.'):
                        blocked_bottom = True
                    if x == 0 or (grid[y][x-1] not in connects_right and grid[y][x-1] != '.'):
                        blocked_left = True
                    if x == len(grid[0]) - 1 or (grid[y][x+1] not in connects_left and grid[y][x+1] != '.'):
                        blocked_right = True

                    blocked_count = blocked_bottom + blocked_left + blocked_right + blocked_top
                    count = connects_to_right + connects_to_left + connects_to_top + connects_to_bottom

                    # Contradiction check for Part 2 guesses
                    if count > 2 or blocked_count > 2:
                        return False

                    if blocked_count == 2:
                        connects_to_bottom = not blocked_bottom
                        connects_to_left = not blocked_left
                        connects_to_right = not blocked_right
                        connects_to_top = not blocked_top
                        count = 2

                    if count == 2:
                        if connects_to_top and connects_to_bottom:
                            grid[y][x] = '|'
                        elif connects_to_left and connects_to_right:
                            grid[y][x] = '-'
                        elif connects_to_bottom and connects_to_right:
                            grid[y][x] = 'F'
                        elif connects_to_bottom and connects_to_left:
                            grid[y][x] = '7'
                        elif connects_to_top and connects_to_right:
                            grid[y][x] = 'L'
                        elif connects_to_top and connects_to_left:
                            grid[y][x] = 'J'
                        stillpossible = True

    return True

##print(area)
deduce(area)
def get_score(area, base_times):
    tim = 0
    for y in range(len(area)):
        for x in range(len(area[0])):
            state = area[y][x]
            base_num = base_times[state]
            temp = base_num*(y+1+1000*x)
            tim += temp
    return tim
            
connects_right = {'-', 'F', 'L'}
connects_left = {'-', '7', 'J'}
connects_bottom = {'|', 'F', '7'}
connects_top = {'|', 'L', 'J'}
all_pipes = {'|', '-', 'F', '7', 'L', 'J'}

directions = [
    (-1, 0, connects_top, connects_bottom),
    (1, 0, connects_bottom, connects_top),
    (0, -1, connects_left, connects_right),
    (0, 1, connects_right, connects_left),
]


def get_candidates(array):
  candidatesget = []
  for y in range(len(array)):
    temp = []
    for x in range(len(array[0])):
        if array[y][x] != '.':
            temp.append([])
        else:
            valid = set(all_pipes)
            for dy, dx, myside, neighbourside in directions:
                modx = dx+x
                mody = dy+y
                if modx < 0 or modx >= len(array[0]) or mody < 0 or mody >= len(array):
                    valid -= myside
                elif array[mody][modx] not in neighbourside and array[mody][modx] != '.':
                    valid -= myside
                elif array[mody][modx] in neighbourside and array[mody][modx] != '.':
                    ## if its in neighbourside, that means it points twrds the square properly,
                    valid &= myside
                if not len(valid):
                    return None
            temp.append(valid)
    candidatesget.append(temp)
  return candidatesget 
def loop_through(array):
	visited = set()
	for y in range(len(array)):
		for x in range(len(array[0])):
			if array[y][x] != '#':
				starty = y
				startx = x
				visited.add((x,y))
				break
		if visited:
			break
	moved = True
	currx = startx
	curry = starty
	
	while moved:
		moved = False

		for dy, dx, myside, neighbourside in directions:
			if array[curry][currx] in myside:
				nx = currx+dx
				ny = curry+dy
				if (nx, ny) not in visited:
					visited.add((nx, ny))
					curry = ny
					currx = nx
					moved = True
					break
	count =  sum(row.count('#') for row in array)
	return len(visited) == len(array)*len(array[0]) - count
	
def solve(grid):
	if not deduce(grid):
		return None
	if has_premature_loop(grid):
		return None
	candidates = get_candidates(grid)
	best_len = 10000
	best_pos = None
	if candidates is None:
		return None
	for y in range(len(candidates)):
		for x in range(len(candidates[0])):
			if 0 < len(candidates[y][x]) < best_len:
				best_len = len(candidates[y][x])
				best_pos = (y, x)
	if not best_pos:
		if loop_through(grid):
			return grid
		else:
			return None
	for cand in candidates[best_pos[0]][best_pos[1]]:
		new_grid = [row[:] for row in grid]

		new_grid[best_pos[0]][best_pos[1]] = cand
		if not deduce(new_grid):
			continue
		elif deduce(new_grid):
			res = solve(new_grid)
			if res is not None:
				return res
			
solved = solve(area)
print(get_score(solved, base_times))