import sys
from collections import Counter

def main(list, part):
    counts = Counter(int(line) for line in list)
    if part == "1":
        selected_three = counts.most_common(3)
    elif part == "2":
        selected_three = counts.most_common()[-3:]
    else:
        raise ValueError("Enter 1 or 2 for which part you are doing of day 01 exercise")

    (a, _), (b, _), (c, _) = selected_three
    return a * b * c

part = input("Which part (1 or 2)? ")
print("Paste in your puzzle input")
print(main(sys.stdin, part))
