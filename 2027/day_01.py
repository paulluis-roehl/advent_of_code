file_name = "day_01-input"

ids = {}
lines = []


def parse(file_name, lines):
    with open(file_name, encoding="utf-8") as file:
        for line in file:
            lines.append(int(line.rstrip("\n")))


def tally(ids, lines):
    for id in lines:
        if id in ids:
            ids[id] += 1
        else:
            ids[id] = 1


def sort(ids):
    sortedIds = []
    for id in ids:
        i = 0
        while i < len(sortedIds) and sortedIds[i][1] > ids[id]:
            i += 1
        sortedIds.insert(i, (id, ids[id]))
    return sortedIds


parse(file_name, lines)
tally(ids, lines)
sortedIds = sort(ids)

print(sortedIds[0], sortedIds[1], sortedIds[2], sortedIds[3])
print("part 1:", sortedIds[0][0] * sortedIds[1][0] * sortedIds[2][0])

print(sortedIds[-1], sortedIds[-2], sortedIds[-3], sortedIds[-4])
print("part 2:", sortedIds[-1][0] * sortedIds[-2][0] * sortedIds[-3][0])
