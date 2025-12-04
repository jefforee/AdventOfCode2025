""" Day 3: Lobby (https://adventofcode.com/2025/day/3)

Notes:
- you get lines of battery
- you can choose 2 numbers in the order it comes in
- find the biggest number in each line and combine
    
Example:
987654321111111
811111111111119
234234234234278
818181911112111

You'll need to find the largest possible joltage each bank can produce. In the above example:

In 987654321111111, you can make the largest joltage possible, 98, by turning on the first two batteries.
In 811111111111119, you can make the largest joltage possible by turning on the batteries labeled 8 and 9, producing 89 jolts.
In 234234234234278, you can make 78 by turning on the last two batteries (marked 7 and 8).
In 818181911112111, the largest joltage you can produce is 92.
The total output joltage is the sum of the maximum joltage from each bank, so in this example, the total output joltage is 98 + 89 + 78 + 92 = 357.
"""


def findLargestBattery(battery):
    firstBiggest = 0 
    secondBiggest = 0
    for i in range(len(str(battery))-1):
        currNum = int(str(battery)[i])
        if currNum > firstBiggest:
            firstBiggest = currNum
            secondBiggest = 0
        elif currNum > secondBiggest:
            secondBiggest = currNum
    
    lastDigit = int(str(battery)[-1]) 
    if int(str(battery)[-1])  > secondBiggest:
        secondBiggest = lastDigit
        
    return int(str(firstBiggest) + str(secondBiggest))
    


def largestVoltage(inputFile):
    voltages = []
    with open(inputFile) as f:
        for line in f:
            line = line.strip()
            voltages.append(line)
            
    totalVoltage = 0
    for voltage in voltages:
        totalVoltage += findLargestBattery(voltage)
    return totalVoltage
        
        
print(largestVoltage("input.txt"))  
