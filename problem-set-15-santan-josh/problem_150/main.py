s = input().strip()

print(s)

current = s
length = len(s)

for _ in range(length - 1):
    last_char = current[-1]       
    rest = current[:-1]           
    current = last_char + rest    
    print(current)