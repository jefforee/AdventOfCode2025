"""Day 7: Laboratories (https://adventofcode.com/2025/day/7)

With your analysis of the manifold complete, you begin fixing the teleporter. However, as you open the side of the teleporter to replace the broken manifold, you are surprised to discover that it isn't a classical tachyon manifold - it's a quantum tachyon manifold.

With a quantum tachyon manifold, only a single tachyon particle is sent through the manifold. A tachyon particle takes both the left and right path of each splitter encountered.

Since this is impossible, the manual recommends the many-worlds interpretation of quantum tachyon splitting: each time a particle reaches a splitter, it's actually time itself which splits. In one timeline, the particle went left, and in the other timeline, the particle went right.

To fix the manifold, what you really need to know is the number of timelines active after a single particle completes all of its possible journeys through the manifold.

.......S.......
.......|.......
......|^.......
......|........
.....|^.^......
.....|.........
....|^.^.^.....
....|..........
....^|^...^....
.....|.........
...^.^|..^.^...
......|........
..^..|^.....^..
.....|.........
.^.^.^|^.^...^.
......|........
In this example, in total, the particle ends up on 40 different timelines.
"""

def prepareDiagram(inputFile: str):
    dic = {}
    with open(inputFile) as f:
        for i, line in enumerate(f):
            line = list(line.strip())
            if i == 0:
                dic[(line.index("S"))] = 1
            else:
                splitterIndexes = [i for i, v in enumerate(line) if v == '^']
                currItems = list(dic.items())
                for idx, value in currItems:
                    if idx in splitterIndexes:
                        if idx+1 in dic:
                            dic[idx+1] += value
                        else:
                            dic[idx+1] = value
                        
                        if idx-1 in dic:
                            dic[idx-1] += value
                        else:
                            dic[idx-1] = value
                            
                        del dic[idx]
            print(dic)
    return sum(dic.values())


print(prepareDiagram("input.txt"))