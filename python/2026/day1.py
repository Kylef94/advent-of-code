from collections import Counter

example = '''57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76'''

test = [int(n) for n in example.split("\n")]

def get_input():
    with open("input.txt") as f:
        data = f.read()
    return [int(n) for n in data.split("\n")]

def part1(data: list[int]):
    count = Counter(data)
    nums = [n[0] for n in count.most_common()[:3]]
    return nums[0] * nums[1] * nums[2]

assert part1(test) == 186276, f"Assertion failed, part1 result: {part1(test)}"

def part2(data: list[int]):
    count = Counter(data)
    nums = [n[0] for n in count.most_common()[:-4:-1]]
    return nums[0] * nums[1] * nums[2]

assert part2(test) == 193050, f"Assertion failed, part2 result: {part2(test)}"

if __name__ == "__main__":
    data = get_input()
    print(f"part 1: {part1(data)}")
    print(f"part 2: {part2(data)}")