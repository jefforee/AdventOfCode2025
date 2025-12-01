""" Day 1: Secret Entrance (https://adventofcode.com/2025/day/1)

Notes:

Part 1:
- Starts at 50
- 0-99 circular
- Can go "L" or "R"
- password is the number of times it lands on 0

Part 2:
- count the number of times any click causes the dial to point at 0, 
regardless of whether it happens during a rotation or at the end of one.

"""

def passwordTool(inputFile, part=1):
    instructions = []
    with open(inputFile) as f:
        for line in f:
            line = line.strip()
            if line:
                instructions.append((line[0], int(line[1:])))  # (direction, value)

    numTimesPassZero = 0
    currLoc = 50

    for direction, value in instructions:
        prevLoc = currLoc

        if part == 1:
            # Only count if we land exactly on 0 at the end of the move
            if direction == 'L':
                currLoc = (currLoc - value) % 100
            else:  # 'R'
                currLoc = (currLoc + value) % 100

            if currLoc == 0:
                numTimesPassZero += 1

        else:  # Part 2
            # Count every time we pass 0, including landing on it
            if direction == 'L':
                currLoc = (currLoc - value) % 100
                # number of times 0 is passed when moving left
                passes = (value - prevLoc + 99) // 100 if value > prevLoc else 0
            else:  # 'R'
                currLoc = (currLoc + value) % 100
                # number of times 0 is passed when moving right
                passes = (prevLoc + value) // 100

            # Add passes and check landing on 0
            numTimesPassZero += passes
            if currLoc == 0:
                numTimesPassZero += 1

    return numTimesPassZero


filename = input("Enter the filename: ")
part = int(input("Enter part (1 or 2): "))
print("Times passed 0:", passwordTool(filename, part))