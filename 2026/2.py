
WAYPOINTS_PATTERN = "roygbv"

def find_next_instruction(current_waypoint_index: int, instruction: str) -> tuple[int, int]:
    distance = 0

    while True :
        current_waypoint_index = (current_waypoint_index + 1) % len(WAYPOINTS_PATTERN)
        distance += 1

        if WAYPOINTS_PATTERN[current_waypoint_index] == instruction:
            return current_waypoint_index, distance

def program_occurences(program: str) -> dict[str, int]:
    result = {}

    for instruction in program:
        if instruction not in result:
            result[instruction] = 0

        result[instruction] += 1

    return result

def completed_placements(occurences: dict[str, int]):
    return all(occurences[k] == 0 for k in occurences)

def available_instructions(occurences: dict[str, int]):
    result = []

    for k, nb in occurences.items():
        if nb > 0:
            result.append(k)

    return result

def main():
    with open("2.txt", "r") as f:
        program = ""
        optimized_program = ""
        global_waypoint_index = 0
        total_distance = 0

        for line in f:
            program += line.strip()

        occurences: dict[str, int] = program_occurences(program)

        while not completed_placements(occurences):
            best_instruction = ""
            best_instruction_distance = 0
            best_instruction_index = -1

            for instruction in available_instructions(occurences):
                current_waypoint_index = global_waypoint_index
                new_index, distance = find_next_instruction(current_waypoint_index, instruction)

                if distance > best_instruction_distance:
                    best_instruction_distance = distance
                    best_instruction_index = new_index
                    best_instruction = instruction

            # found
            occurences[best_instruction] -= 1
            global_waypoint_index = best_instruction_index
            total_distance += best_instruction_distance
            optimized_program += best_instruction

        print(f"optimized program = {optimized_program}")
        print(f"total distance = {total_distance}")


if __name__ == "__main__":
    main()
