from pathlib import Path

program = (Path(__file__).parent / "input2.txt").read_text().strip()

path = "roygbv"
dict = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}

dist = 0
current_point = 0
for char in program:
    if dict[char] < current_point:
        dist += 6 - current_point + dict[char]
    elif dict[char] > current_point:
        dist += dict[char] - current_point
    else:
        dist += 6
    current_point = dict[char]

print(dist)

# rrgbvvv   6,5,6,6,5,5
#  i
#   c
#   j
sorted_program = sorted(("r" + program), key=lambda x: dict[x])


c = 0
dist = 0
i = 0
j = len(sorted_program) - 1
while i < j:
    if c < j:
        if c + 1 < len(sorted_program) and sorted_program[c] == sorted_program[c + 1]:
            dist += 6
            c += 1
            i = c
        else:
            dist += dict[sorted_program[j]] - dict[sorted_program[i]]
            c = j
            i += 1
    else:
        if c - 1 >= 0 and sorted_program[c] == sorted_program[c - 1]:
            dist += 6
            c -= 1
            j = c
        elif c - 1 >= 0:
            dist += 6 - dict[sorted_program[c]] + dict[sorted_program[c - 1]]
            c -= 1
            j = c

print("reprogrammed distance:", dist)
