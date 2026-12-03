file_name = "day_03-input"


def parse(file_name, lines):
    with open(file_name, encoding="utf-8") as file:
        for line in file:
            l = line.rstrip("\n")
            lines.append([(c == "#") for c in l])


def findSquares(field):
    fieldX = len(field)
    fieldY = len(field[0])
    numSquares = 0

    def findNextInCol(x, y):
        i = x
        while i < fieldX:
            if field[i][y]:
                return (i, y)
            else:
                i += 1
        return (-1, -1)

    def findNextInRow(x, y):
        j = y
        while j < fieldY:
            if field[x][j]:
                return (x, j)
            else:
                j += 1
        return (-1, -1)

    for i in range(fieldX - 1):
        for j in range(fieldY - 1):
            if field[i][j]:
                c2 = findNextInRow(i, j + 1)
                while c2[0] != -1:
                    c3 = findNextInCol(i + 1, j)
                    while c3[0] != -1:
                        lenX = c3[0] - i
                        lenY = c2[1] - j
                        numSquares += field[c3[0]][c2[1]] and (lenX == lenY)
                        c3 = findNextInCol(c3[0] + 1, c3[1])
                    c2 = findNextInRow(c2[0], c2[1] + 1)

    return numSquares


lines = []
parse("day_03-input", lines)
print(findSquares(lines))
