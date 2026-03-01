n = int(input())

# Store all processes in a list (each as a list of fields)
processes = []

for _ in range(n):
    line = input().strip()
    parts = line.split()
    processes.append(parts)

# Read pkill command
last_line = input().strip().split()
kill_cmd = last_line[1]   # the command name to kill

# Filter remaining processes (preserve original order)
remaining = []
for proc in processes:
    # COMMAND is in field index 4
    if proc[4] != kill_cmd:
        remaining.append(proc)

# Print count
print(len(remaining))

# Print remaining processes in original format
for proc in remaining:
    print(proc[0], proc[1], proc[2], proc[3], proc[4])
