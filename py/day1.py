from collections import Counter
content = []
with open("day1new.txt", "r", encoding= 'utf-8') as file:
    content.append(file.read().splitlines())

##print(content)

### we wanna use counter on this

counted = Counter(content[0])

print(list(counted.most_common())[:3]) 
prod = 1
for nested in list(counted.most_common())[:3]:
    prod = prod * int(nested[0])
print(prod)
prod = 1
for nested in (list(counted.most_common())[-3:]):
    prod = prod * int(nested[0])
print(prod)
    
