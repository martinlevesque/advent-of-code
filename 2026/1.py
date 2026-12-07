from collections import Counter

def main():
    records = []

    with open("1.txt", "r") as f:
        for line in f:
            n = int(line.strip())
            records.append(n)

    counts = Counter(records)

    most_common = counts.most_common(3)

    print(most_common)

    print(most_common[0][0])
    result = most_common[0][0] * most_common[1][0] * most_common[2][0]
    print(f"result = {result}")


if __name__ == "__main__":
    main()
