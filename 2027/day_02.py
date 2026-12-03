file_name = "day_02-input"


def parse(file_name, lines):
    with open(file_name, encoding="utf-8") as file:
        for line in file:
            lines.append(line.rstrip("\n"))


def coloursToNumbers(line):
    numbers = []
    for c in line:
        match c:
            case "r":
                numbers.append(6)
            case "o":
                numbers.append(1)
            case "y":
                numbers.append(2)
            case "g":
                numbers.append(3)
            case "b":
                numbers.append(4)
            case "v":
                numbers.append(5)
    return numbers


def move(numbers):
    pos = 6
    dist = 0
    for n in numbers:
        if n == pos:
            dist += 6
        elif n > pos:
            dist += n - pos
        elif n < pos:
            dist += 6 + n - pos
        pos = n
    return dist


lines = []
parse(file_name, lines)
line = lines[0]
numbers = coloursToNumbers(line)
print("part 1:", move(numbers))

maxOrder = sorted(numbers, reverse=True)
print("part 2:", move(maxOrder))
