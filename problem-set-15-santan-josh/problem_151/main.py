N = int(input())

num = 1   

for row in range(1, N + 1):
    line = ""
    for _ in range(row):
        line += str(num) + " "
        num += 1
    print(line[:-1]) 