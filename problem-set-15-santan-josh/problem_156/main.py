n = int(input())

totals = {}

for _ in range(n):
    parts = input().strip().split()
    user = parts[0]
    cpu = float(parts[2])

    if user in totals:
        totals[user] = totals[user] + cpu
    else:
        totals[user] = cpu

items = []
for user in totals:
    items.append([user, totals[user]])

length = len(items)
for i in range(length):
    for j in range(length - 1):
        if items[j][1] < items[j+1][1]:
            temp = items[j]
            items[j] = items[j+1]
            items[j+1] = temp


for i in range(length):
    value = items[i][1]
    value = int(value * 10 + 0.5) / 10.0
    items[i][1] = value

for entry in items:
    print(entry[0], entry[1])