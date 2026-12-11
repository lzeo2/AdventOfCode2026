import math

def solve_word_pass(seed, start_pos, password_length):
    L0 = len(seed)
    password = []

    for i in range(password_length):
        pos = start_pos + i

        while pos > L0:
            target = 2 * (pos - L0)
            n = math.isqrt(target)
            while n * (n + 1) < target:
                n += 1

            prev_len = L0 + (n - 1) * n // 2
            offset = pos - prev_len
            pos = 2 * n - offset

        password.append(seed[pos - 1])

    return "".join(password)

seed = "krdhjtcf"
part1_start = 1589
part2_start = 1589 + 100_000_000_000_000
length = 16

print("Part 1:", solve_word_pass(seed, part1_start, length))
print("Part 2:", solve_word_pass(seed, part2_start, length))

