"""Day 5: Cafeteria (https://adventofcode.com/2025/day/5)
--- Part Two ---
The Elves start bringing their spoiled inventory to the trash chute at the back of the kitchen.

So that they can stop bugging you when they get new inventory, the Elves would like to know all of the IDs that the fresh ingredient ID ranges consider to be fresh. An ingredient ID is still considered fresh if it is in any range.

Now, the second section of the database (the available ingredient IDs) is irrelevant. Here are the fresh ingredient ID ranges from the above example:

3-5
10-14
16-20
12-18
The ingredient IDs that these ranges consider to be fresh are 3, 4, 5, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, and 20. So, in this example, the fresh ingredient ID ranges consider a total of 14 ingredient IDs to be fresh.

Process the database file again. How many ingredient IDs are considered to be fresh according to the fresh ingredient ID ranges?

"""


def getIngredients(inputFile):
    with open(inputFile) as f:
        parts = f.read().strip().split("\n\n")
        rangeIngredients = parts[0].split("\n")
        availableIngredients = parts[1].split("\n")
    return rangeIngredients, availableIngredients


def optimizeRange(listOfRanges):
    rangeSplit = list(map(lambda parts: list(map(int, parts.split("-"))), listOfRanges))
    rangeSplit.sort(key=lambda x: int(x[0]))
    prevRange = rangeSplit[0]
    newRange = []
    for i in range(1, len(rangeSplit)):
        currRange = rangeSplit[i]
        print(prevRange, currRange, newRange)
        if prevRange[1] >= currRange[0]:
            prevRange[1] = max(prevRange[1], currRange[1])
            prevRange[0] = min(prevRange[0], currRange[0])
        else:
            newRange.append(prevRange)
            prevRange = currRange
    newRange.append(prevRange)
    return newRange

def countTotalFreshIngredients(rangeIngredients):
    freshCount = 0
    for lowerBound, upperBound in rangeIngredients:
        freshCount += (upperBound - lowerBound) + 1
    return freshCount

rangeIngredients, availableIngredients = getIngredients("input.txt")

optimalRange = optimizeRange(rangeIngredients)

print(countTotalFreshIngredients(optimalRange))

