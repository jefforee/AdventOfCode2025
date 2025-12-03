""" Day 2: Gift Shop (https://adventofcode.com/2025/day/2)

Notes:
- products are in a certain range
    - ranges are split by commas (,) and ranges are sep by dashes(-)
    - ex: 11-22,95-115,998-1012
- if number contains duplicates of itself, it is invalid 
    - example 123123 is invalid
    
Example:
11-22,95-115,998-1012,1188511880-1188511890,222220-222224,
1698522-1698528,446443-446449,38593856-38593862,565653-565659,
824824821-824824827,2121212118-2121212124

Your job is to find all of the invalid IDs that appear in the given ranges. In the above example:
    - 11-22 has two invalid IDs, 11 and 22.
    - 95-115 has one invalid ID, 99.
    - 998-1012 has one invalid ID, 1010.
    - 1188511880-1188511890 has one invalid ID, 1188511885.
    - 222220-222224 has one invalid ID, 222222.
    - 1698522-1698528 contains no invalid IDs.
    - 446443-446449 has one invalid ID, 446446.
    - 38593856-38593862 has one invalid ID, 38593859.
    - The rest of the ranges contain no invalid IDs.
"""

def isInvalid(num):
    length = len(str(num))
    return str(num)[length//2:] == str(num)[:length//2]

def sumOfInvalidID(inputFile):
    ranges = []
    with open(inputFile) as f:
        line = f.readline().strip()   
        allRanges = line.split(',')
        for range_str in allRanges:
            start, end = range_str.split('-')
            ranges.append((int(start), int(end)))

    invalidIDs = []
    for (start, end) in ranges:
        for num in range(start, end+1):
            if isInvalid(num):
                invalidIDs.append(num)

    return sum(invalidIDs)

print(sumOfInvalidID("input.txt"))
