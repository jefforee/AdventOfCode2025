""" Day 4: Printing Department (https://adventofcode.com/2025/day/4)

Notes:
- paper rolls are "@"
- look at adjacent locations, if there are fewer than four your can access with forklift 

--- Part Two ---
Now, the Elves just need help accessing as much of the paper as they can.

Once a roll of paper can be accessed by a forklift, it can be removed. Once a roll of paper is removed, the forklifts might be able to access more rolls of paper, which they might also be able to remove. How many total rolls of paper could the Elves remove if they keep repeating this process?

Starting with the same example as above, here is one way you could remove as many rolls of paper as possible, using highlighted @ to indicate that a roll of paper is about to be removed, and using x to indicate that a roll of paper was just removed:

Initial state:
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

Remove 13 rolls of paper:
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

Remove 12 rolls of paper:
.......x..
.@@.x.x.@x
x@@@@...@@
x.@@@@..x.
.@.@@@@.x.
.x@@@@@@.x
.x.@.@.@@@
..@@@.@@@@
.x@@@@@@@.
....@@@...

Remove 7 rolls of paper:
..........
.x@.....x.
.@@@@...xx
..@@@@....
.x.@@@@...
..@@@@@@..
...@.@.@@x
..@@@.@@@@
..x@@@@@@.
....@@@...

Remove 5 rolls of paper:
..........
..x.......
.x@@@.....
..@@@@....
...@@@@...
..x@@@@@..
...@.@.@@.
..x@@.@@@x
...@@@@@@.
....@@@...

Remove 2 rolls of paper:
..........
..........
..x@@.....
..@@@@....
...@@@@...
...@@@@@..
...@.@.@@.
...@@.@@@.
...@@@@@x.
....@@@...

Remove 1 roll of paper:
..........
..........
...@@.....
..x@@@....
...@@@@...
...@@@@@..
...@.@.@@.
...@@.@@@.
...@@@@@..
....@@@...

Remove 1 roll of paper:
..........
..........
...x@.....
...@@@....
...@@@@...
...@@@@@..
...@.@.@@.
...@@.@@@.
...@@@@@..
....@@@...

Remove 1 roll of paper:
..........
..........
....x.....
...@@@....
...@@@@...
...@@@@@..
...@.@.@@.
...@@.@@@.
...@@@@@..
....@@@...

Remove 1 roll of paper:
..........
..........
..........
...x@@....
...@@@@...
...@@@@@..
...@.@.@@.
...@@.@@@.
...@@@@@..
....@@@...
Stop once no more rolls of paper are accessible by a forklift. In this example, a total of 43 rolls of paper can be removed.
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
                    paperGrid[row][col] = 'x'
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


paperGrid = generatePaperGrid("input.txt")

totalRolls = 0
while True:
    currRolls = numberOfPaperAccessible(paperGrid)
    if currRolls > 0:
        totalRolls += currRolls
        print("Current addition: ", currRolls, "now total of ", totalRolls)
    else:
        print("Total: ", totalRolls)
        break