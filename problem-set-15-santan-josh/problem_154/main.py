N = int(input())

counts = {}   

for _ in range(N):
    name = input().strip()

    last_dot = -1
    for i in range(len(name)):
        if name[i] == '.':
            last_dot = i

    ext = ""
    for j in range(last_dot + 1, len(name)):
        ext += name[j]

    lower_ext = ""
    for ch in ext:
        if "A" <= ch <= "Z":
            lower_ext += chr(ord(ch) + 32)
        else:
            lower_ext += ch

    if lower_ext in counts:
        counts[lower_ext] = counts[lower_ext] + 1
    else:
        counts[lower_ext] = 1

keys = sorted(counts.keys())

for key in keys:
    print(key + "\t" + str(counts[key]))