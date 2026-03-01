N = int(input())

results = []  

for _ in range(N):
    full = input().strip()

    space_index = 0
    for i in range(len(full)):
        if full[i] == " ":
            space_index = i
            break

    first_initial = full[0]
    last_initial = full[space_index + 1]

    if "a" <= first_initial <= "z":
        first_initial = chr(ord(first_initial) - 32)
    if "a" <= last_initial <= "z":
        last_initial = chr(ord(last_initial) - 32)

    results.append(first_initial + last_initial)

for abbr in results:
    print(abbr)