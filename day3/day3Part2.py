"""Day 3: Lobby (https://adventofcode.com/2025/day/3)

Notes:
- it looks like we might want to have two stacks:
    - one stack goes left to right, adding numbers

--- Part Two ---
The escalator doesn't move. The Elf explains that it probably needs more joltage to overcome the static friction of the system and hits the big red "joltage limit safety override" button. You lose count of the number of times she needs to confirm "yes, I'm sure" and decorate the lobby a bit while you wait.

Now, you need to make the largest joltage by turning on exactly twelve batteries within each bank.

The joltage output for the bank is still the number formed by the digits of the batteries you've turned on; the only difference is that now there will be 12 digits in each bank's joltage output instead of two.

Consider again the example from before:

987654321111111
811111111111119
234234234234278
818181911112111
Now, the joltages are much larger:

In 987654321111111, the largest joltage can be found by turning on everything except some 1s at the end to produce 987654321111.
In the digit sequence 811111111111119, the largest joltage can be found by turning on everything except some 1s, producing 811111111119.
In 234234234234278, the largest joltage can be found by turning on everything except a 2 battery, a 3 battery, and another 2 battery near the start to produce 434234234278.
In 818181911112111, the joltage 888911112111 is produced by turning on everything except some 1s near the front.
The total output joltage is now much larger: 987654321111 + 811111111119 + 434234234278 + 888911112111 = 3121910778619.

What is the new total output joltage?
"""

"""
- we basically want something like a DP?
- go down a number like 987654321111111 and decide either to take or not take that number
- needs to make up 12 digits
- and only matters for [0, n-12]
"""

# def findLargestBattery(battery):
#     firstBiggest = 0
#     secondBiggest = 0
#     for i in range(len(str(battery))-1):
#         currNum = int(str(battery)[i])
#         if currNum > firstBiggest:
#             firstBiggest = currNum
#             secondBiggest = 0
#         elif currNum > secondBiggest:
#             secondBiggest = currNum

#     lastDigit = int(str(battery)[-1])
#     if int(str(battery)[-1])  > secondBiggest:
#         secondBiggest = lastDigit

#     return int(str(firstBiggest) + str(secondBiggest))


def findLargestBattery(battery: str):
    stack = []
    remove = len(battery) - 12
    for digit in battery:
        while remove > 0 and stack and stack[-1] < digit:
            stack.pop()
            remove -= 1
        stack.append(digit)
    return int("".join(stack[:12]))


def largestVoltage(inputFile):
    voltages = []
    with open(inputFile) as f:
        for line in f:
            line = line.strip()
            voltages.append(line)

    totalVoltage = 0
    for voltage in voltages:
        totalVoltage += findLargestBattery(str(voltage))
    return totalVoltage


print(largestVoltage("input.txt"))
