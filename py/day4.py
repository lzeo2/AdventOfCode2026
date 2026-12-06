def do_action(string):
    unique = max(1, len(set(string) - {'?'}))
    for L in range(unique, len(string) + 1):
        array = [list(string[i : i + L].ljust(L, '?')) for i in range(0, len(string), L)]
        valid = True
        for col in range(L):
            target = None
            for row in range(len(array)):
                char = array[row][col]
                if char == '?':
                    continue
                if not target:
                    target = char
                elif char != target:
                    valid = False
                    break
            if not valid:
                break
        if valid:
            return L

        
count = 0
with open("day4new.txt", "r", encoding="utf-8") as file:
    temp = ''
    for line in file:
        if line.strip():
            temp += line.strip('\n')
    print(do_action(temp))