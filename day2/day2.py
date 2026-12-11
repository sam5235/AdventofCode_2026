from pathlib import Path

program = (Path(__file__).parent / "input2.txt").read_text().strip()

path = "roygbv"
dict = {c: i for i, c in enumerate(path)}

dist = 0
current_point = 0
for char in program:
    if dict[char] == current_point:
        dist += 6
    else:
        dist += 6 - (current_point - dict[char]) % 6
    current_point = dict[char]

print(dist)


counts = [0] * 6
for char in program:
    counts[dict[char]] += 1

dist = curr = 0
left = len(program)
while left:
    if counts[curr]:
        dist += 6
        counts[curr] -= 1
        left -= 1
    else:
        for back in range(1, 6):
            nxt = (curr - back) % 6
            if counts[nxt]:
                dist += 6 - back
                counts[nxt] -= 1
                left -= 1
                curr = nxt
                break


print("reprogrammed distance:", dist)
