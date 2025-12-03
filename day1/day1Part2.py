""" Day 1: Secret Entrance (https://adventofcode.com/2025/day/1)

Part 2:
- count the number of times any click causes the dial to point at 0, 
regardless of whether it happens during a rotation or at the end of one.
"""

def passwordTool(inputFile):
	instructions = []
	with open(inputFile) as f:
		for line in f:
			line = line.strip() 
			instructions.append((line[0], int(line[1:]))) # split into (direction, value)

	numTimesPassZero = 0
	currLoc = 50
	for (direction, value) in instructions:
		rotation = -value if direction == 'L' else value
		
		if currLoc > 0 and currLoc + rotation < 0:
			numTimesPassZero += 1
		
		currLoc += rotation
		
		if currLoc > 100 or currLoc <= -100:
			numTimesPassZero += (abs(currLoc) // 100)
		elif currLoc % 100 == 0:
			numTimesPassZero += 1
		
		currLoc %= 100

	return numTimesPassZero

filename = input("Enter the filename: ")
print(passwordTool(filename))
