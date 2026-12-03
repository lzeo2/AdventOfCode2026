from collections import Counter
relays = ['r','o','y','g','b',"v"]
with open("day2new.txt", "r", encoding="utf-8") as file:
    content = file.read().strip()
contents = []
def calculate_distance(targetletter, current):
    indexoftarletter = relays.index(targetletter)
    indexofcurr = relays.index(current)
    if indexoftarletter < indexofcurr:
        return indexoftarletter - indexofcurr + 6
    elif indexofcurr == indexoftarletter:
        return 6
    elif indexofcurr < indexoftarletter:
        return indexoftarletter - indexofcurr
    
for i in range(len(content)):
    contents.append(content[i])
print(contents)

counted = Counter(contents)
print(counted)
current = 'r'
distance = 0 
while any(counted.values()):
    for letter, count in counted.items():
        print(letter)
        best_letter = max(
        (letter for letter, count in counted.items() if count > 0),
        key=lambda letter: calculate_distance(letter, current)
    )
    distance += calculate_distance(best_letter, current)
    current = best_letter
    counted[best_letter] -= 1    
    print(distance)
## def calculate_distance(targetletter, current):



### use a Counter, to detemine the amoiunt 