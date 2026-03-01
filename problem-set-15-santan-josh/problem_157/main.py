n = int(input())

total_mem = 0.0

for _ in range(n):
    parts = input().strip().split()
    mem = float(parts[3])   
    total_mem = total_mem + mem

if total_mem > 90:
    print("Critical!")
elif total_mem > 70:
    print("Warning!")
else:
    print("OK")
