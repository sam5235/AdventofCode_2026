from collections import Counter
from pathlib import Path
import heapq

input_path = Path(__file__).parent / "input1.txt"

with open(input_path) as f:
    numbers = [int(line) for line in f if line.strip()]

counts = Counter(numbers)
mc = counts.most_common(3)
print("Most common numbers:", mc[0][0] * mc[1][0] * mc[2][0])

ls = heapq.nsmallest(3, counts.items(), key=lambda x: x[1])
print("Least common numbers:", ls[0][0] * ls[1][0] * ls[2][0])
