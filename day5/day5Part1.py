"""Day 5: Cafeteria (https://adventofcode.com/2025/day/5)
The database operates on ingredient IDs. It consists of a list of fresh ingredient ID ranges, a blank line, and a list of available ingredient IDs. For example:

3-5
10-14
16-20
12-18

1
5
8
11
17
32
The fresh ID ranges are inclusive: the range 3-5 means that ingredient IDs 3, 4, and 5 are all fresh. The ranges can also overlap; an ingredient ID is fresh if it is in any range.

The Elves are trying to determine which of the available ingredient IDs are fresh. In this example, this is done as follows:

Ingredient ID 1 is spoiled because it does not fall into any range.
Ingredient ID 5 is fresh because it falls into range 3-5.
Ingredient ID 8 is spoiled.
Ingredient ID 11 is fresh because it falls into range 10-14.
Ingredient ID 17 is fresh because it falls into range 16-20 as well as range 12-18.
Ingredient ID 32 is spoiled.
So, in this example, 3 of the available ingredient IDs are fresh.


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

def countFreshIngredients(rangeIngredients, availableIngredients):
    freshCount = 0
    for availableIngredient in availableIngredients:
        for lowerBound, upperBound in rangeIngredients:
            if lowerBound <= int(availableIngredient) <= upperBound:
                freshCount += 1
    return freshCount

rangeIngredients, availableIngredients = getIngredients("input.txt")

optimalRange = optimizeRange(rangeIngredients)

print(countFreshIngredients(optimalRange, availableIngredients))

