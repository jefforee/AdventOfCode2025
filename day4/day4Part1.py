""" Day 4: Printing Department (https://adventofcode.com/2025/day/4)

Notes:
- paper rolls are "@"
- look at adjacent locations, if there are fewer than four your can access with forklift 

The rolls of paper (@) are arranged on a large grid; the Elves even have a helpful diagram (your puzzle input) indicating where everything is located.

For example:

..@@.@@@@.
@@@.@.@.@@
@@@@@.@.@@
@.@@@@..@.
@@.@@@@.@@
.@@@@@@@.@
.@.@.@.@@@
@.@@@.@@@@
.@@@@@@@@.
@.@.@@@.@.
The forklifts can only access a roll of paper if there are fewer than four rolls of paper in the eight adjacent positions. If you can figure out which rolls of paper the forklifts can access, they'll spend less time looking and more time breaking down the wall to the cafeteria.

In this example, there are 13 rolls of paper that can be accessed by a forklift (marked with x):

..xx.xx@x.
x@@.@.@.@@
@@@@@.x.@@
@.@@@@..@.
x@.@@@@.@x
.@@@@@@@.@
.@.@.@.@@@
x.@@@.@@@@
.@@@@@@@@.
x.x.@@@.x.
"""


def numberOfPaperAccessible(paperGrid):
    totalRolls = 0
    for row in range(len(paperGrid)):
        for col in range(len(paperGrid[row])):
            adjacentRolls = 0
            if paperGrid[row][col] == '@':
                for dx, dy in ((0,1), (1,0), (0,-1), (-1,0), (-1,-1), (1, 1), (-1, 1), (1,-1)):
                    newX, newY = row+dx, col+dy
                    if newX < 0 or newY < 0 or newX >= len(paperGrid) or newY >= len(paperGrid[row]):
                        continue
                    if paperGrid[newX][newY] == '@':
                        adjacentRolls += 1
                if adjacentRolls < 4:
                    totalRolls += 1
    return totalRolls
            
    
    
def generatePaperGrid(inputFile):
    paperGrid = []
    with open(inputFile) as f:
        for line in f:
            currLine = []
            for char in line.strip():
                currLine.append(char)
            paperGrid.append(currLine)
    return paperGrid


print(numberOfPaperAccessible(generatePaperGrid("input.txt")))