N = int(input())

images = []

for _ in range(N):
    name = input().strip()

    last_dot = -1
    for i in range(len(name)):
        if name[i] == ".":
            last_dot = i

    ext = ""
    for j in range(last_dot + 1, len(name)):
        ext += name[j]

    lower = ""
    for ch in ext:
        if "A" <= ch <= "Z":
            lower += chr(ord(ch) + 32)
        else:
            lower += ch

    if lower == "png" or lower == "jpg" or lower == "jpeg":
        images.append(name)

sorted_images = sorted(images)

print(len(sorted_images))
for filename in sorted_images:
    print(filename)