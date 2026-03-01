N = int(input())

extensions = []

for _ in range(N):
    name = input().strip()

    last_dot = -1
    for i in range(len(name)):
        if name[i] == '.':
            last_dot = i

    ext = ""
    for j in range(last_dot + 1, len(name)):
        ext += name[j]

    extensions.append(ext)

for e in extensions:
    print(e)