"""Day 5: Trash Compactor (https://adventofcode.com/2025/day/6)

Cephalopod math doesn't look that different from normal math. The math worksheet (your puzzle input) consists of a list of problems; each problem has a group of numbers that need to be either added (+) or multiplied (*) together.

However, the problems are arranged a little strangely; they seem to be presented next to each other in a very long horizontal list. For example:

123 328  51 64 
 45 64  387 23 
  6 98  215 314
*   +   *   +  
Each problem's numbers are arranged vertically; at the bottom of the problem is the symbol for the operation that needs to be performed. Problems are separated by a full column of only spaces. The left/right alignment of numbers within each problem can be ignored.

So, this worksheet contains four problems:

123 * 45 * 6 = 33210
328 + 64 + 98 = 490
51 * 387 * 215 = 4243455
64 + 23 + 314 = 401
To check their work, cephalopod students are given the grand total of adding together all of the answers to the individual problems. In this worksheet, the grand total is 33210 + 490 + 4243455 + 401 = 4277556.
"""

from functools import reduce

def prepareSheet(inputFile):
    finalSheet = []
    with open(inputFile) as f:
        for line in f:
            finalSheet.append(line.split())
    return finalSheet

def add(x, y):
    return x + y

def multiply(x, y):
    return x * y

def findOperation(op):
    if op == "*":
        return multiply
    else:
        return add

def calculateSheet(sheet):
    # Total numbers to go through
    totalSum = 0
    lastRow = len(sheet) - 1
    for col in range(len(sheet[0])):
        operation = findOperation(sheet[lastRow][col])
        totalSum += reduce(operation, [int(x[col]) for x in sheet[:lastRow]])
    return totalSum
        


sheet = prepareSheet("input.txt")
print("Total sum is: ", calculateSheet(sheet))