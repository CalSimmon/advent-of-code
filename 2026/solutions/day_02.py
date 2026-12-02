def parse_input(data):
    pattern = "roygbv"
    return (pattern, data.strip())


def part1(parsed_data):
    curr_idx = 0
    pattern, data = parsed_data
    total = 0
    for c in data:
        idx = pattern.index(c)
        dist = 0
        if idx <= curr_idx:
            dist = (len(pattern) - curr_idx) + idx
        else:
            dist = idx - curr_idx
        total += dist
        curr_idx = idx
        print(f"Moved {dist} spaces to next {c}")

    return total


def part2(parsed_data):
    curr_idx = 0
    pattern, data = parsed_data
    used = set(data)
    num_transitions = len(used) - 1
    transition = 0
    while used:
        max = ("", 0, 0)
        for c in used:
            idx = pattern.index(c)
            if idx == curr_idx:
                max = (c, 0, idx)
                break
            else:
                if idx <= curr_idx:
                    dist = (len(pattern) - curr_idx) + idx
                else:
                    dist = idx - curr_idx
                if dist > max[1]:
                    max = (c, dist, idx)
        transition += max[1]
        print(f"Transition from {pattern[curr_idx]} to {max[0]} is {max[1]} spaces")
        curr_idx = max[2]
        used.remove(max[0])

    total = ((len(data) - num_transitions) * len(pattern)) + transition
    return total


def solve(part, input_path):
    with open(input_path, "r") as f:
        parsed_data = parse_input(f.read())

    answers = "\n--- ANSWERS ---"

    if part is None or part == 1:
        print("--- PART 1 ---")
        answer1 = part1(parsed_data)
        answers += f"\nPART1 - Moved {answer1} total spaces"

    if part is None or part == 2:
        print("\n--- PART 2 ---")
        answer2 = part2(parsed_data)
        answers += f"\nPART2 - Moved {answer2} total spaces"

    print(answers)
