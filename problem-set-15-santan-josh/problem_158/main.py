n = int(input())

# Dictionary: command → total memory
mem_totals = {}

# Process each entry
for _ in range(n):
    parts = input().strip().split()

    command = parts[4]         # COMMAND field
    mem = float(parts[3])      # %MEM field

    if command in mem_totals:
        mem_totals[command] = mem_totals[command] + mem
    else:
        mem_totals[command] = mem

# Convert dictionary to list of [command, total_mem]
items = []
for cmd in mem_totals:
    items.append([cmd, mem_totals[cmd]])

# ---- MANUAL ALPHABETICAL SORT (bubble sort) ----
length = len(items)
for i in range(length):
    for j in range(length - 1):
        if items[j][0] > items[j + 1][0]:
            temp = items[j]
            items[j] = items[j + 1]
            items[j + 1] = temp

# ---- MANUAL ROUNDING TO 1 DECIMAL PLACE ----
for i in range(length):
    value = items[i][1]
    value = int(value * 10 + 0.5) / 10.0
    items[i][1] = value

# Print results
for entry in items:
    print(entry[0], entry[1])
