""" Day 1: Secret Entrance (https://adventofcode.com/2025/day/1)

Notes:
- Starts at 50
- 0-99 circular
- Can go "L" or "R"
- password is the number of times it lands on 0
"""

def passwordTool(inputFile):
	instructions = []
	with open(inputFile) as f:
		for line in f:
			line = line.strip() 
			instructions.append((line[0], int(line[1:]))) # split into (direction, value)

	numTimesHitZero = 0
	currLoc = 50
	for (direction, value) in instructions:
		if direction == 'L':
			currLoc = (currLoc - value) % 100
		else:
			currLoc = (currLoc + value) % 100

		if currLoc == 0:
			numTimesHitZero += 1

	return numTimesHitZero

filename = input("Enter the filename: ")
print(passwordTool(filename))