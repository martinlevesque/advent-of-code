import math
from collections import Counter

def main():
    records = []

    with open("1.txt", "r") as f:
        for line in f:
            n = int(line.strip())
            records.append(n)

    counts = Counter(records)

    most_common = counts.most_common()

    result_most_common = most_common[0][0] * most_common[1][0] * most_common[2][0]
    print(f"result_most_common = {result_most_common}")

    result_least_common = math.prod(x[0] for x in counts.most_common()[-3:])
    print(f"result_least_common = {result_least_common}")


if __name__ == "__main__":
    main()
