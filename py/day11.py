rng = {(2026, 2026)}
with open("day11new.txt", "r", encoding="utf-8") as file:
    for line in reversed(file.readlines()):
        line = line.strip()
        parts = line.split(" ")
        new_rng = set()
        for lo, hi in rng:
            temp = [0,0]
            if 'if' not in line and '+' in line:
                lo = lo - int(parts[4])
                hi = hi - int(parts[4])
                new_rng.add((lo, hi))
            elif 'if' not in line and '-' in line:
                x = int(parts[2])
                lo, hi = x - hi, x - lo
                new_rng.add((lo, hi))
                ## elif 'if' in line and '-' in line:
                
            elif 'if' in line and '+' in line:
                target = int(parts[8])
                ##print(parts)
                temp[0] = lo - int(parts[4])
                temp[1] = hi - int(parts[4])
                pass_lo = lo
                pass_hi = hi
                if '>' in line:  ## if the input must be larger than the target, then any number below or equal to x must be untouched and 'pass throguh'
                    pass_hi = min(target, pass_hi)
                    temp[0] = max(target+1, temp[0])
                if '<' in line:
                    pass_lo = max(pass_lo, target)  
                    temp[1] = min(temp[1], target-1)

                if temp[1] >= temp[0]:
                    new_rng.add((temp[0], temp[1]))
                if pass_lo <= pass_hi:
                    new_rng.add((pass_lo, pass_hi))
            elif 'if' in line and '-' in line:
                target = int(parts[8])
               ## print(parts)
                X = int(parts[2])
                temp[0], temp[1] = X-hi, X-lo
                pass_lo = lo
                pass_hi = hi
                if '>' in line:  ## if the input must be larger than the target, then any number below or equal to x must be untouched and 'pass throguh'
                    pass_hi = min(target, pass_hi)
                    temp[0] = max(target+1, temp[0])
                if '<' in line:
                    pass_lo = max(pass_lo, target)  
                    temp[1] = min(temp[1], target-1)

                if temp[1] >= temp[0]:
                    new_rng.add((temp[0], temp[1]))
                if pass_lo <= pass_hi:
                    new_rng.add((pass_lo, pass_hi))
                    
        merged = []
        for lo, hi in sorted(new_rng):
            if merged and lo <= merged[-1][1] + 1:
                merged[-1] = (merged[-1][0], max(merged[-1][1], hi))
            else:
                merged.append((lo, hi))
        rng = set(merged)

print(rng)
print(sum(hi - lo + 1 for lo, hi in rng))