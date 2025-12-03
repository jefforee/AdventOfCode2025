""" Day 2: Gift Shop (https://adventofcode.com/2025/day/2)

Notes:
- products are in a certain range
    - ranges are split by commas (,) and ranges are sep by dashes(-)
    - ex: 11-22,95-115,998-1012
- if number contains duplicates of itself, it is invalid 
    - example 123123 is invalid
    
The clerk quickly discovers that there are still invalid IDs in the ranges in your list. Maybe the young Elf was doing other silly patterns as well?

Now, an ID is invalid if it is made only of some sequence of digits repeated at least twice. So, 12341234 (1234 two times), 123123123 (123 three times), 1212121212 (12 five times), and 1111111 (1 seven times) are all invalid IDs.

From the same example as before:

11-22 still has two invalid IDs, 11 and 22.
95-115 now has two invalid IDs, 99 and 111.
998-1012 now has two invalid IDs, 999 and 1010.
1188511880-1188511890 still has one invalid ID, 1188511885.
222220-222224 still has one invalid ID, 222222.
1698522-1698528 still contains no invalid IDs.
446443-446449 still has one invalid ID, 446446.
38593856-38593862 still has one invalid ID, 38593859.
565653-565659 now has one invalid ID, 565656.
824824821-824824827 now has one invalid ID, 824824824.
2121212118-2121212124 now has one invalid ID, 2121212121.
Adding up all the invalid IDs in this example produces 4174379265.


"""

def repeatedSubstring(value):
    strVal = str(value)
    valLen = len(strVal)
    for i in range(1, valLen//2 + 1):
        substring = strVal[:i]
        if substring * (valLen //i) == strVal:
            return True
    return False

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
            if repeatedSubstring(num):
                invalidIDs.append(num)

    return sum(invalidIDs)

print(sumOfInvalidID("input.txt"))
