lines = 0
chars = 0

with open("a.text", encoding="utf-8") as f:
    for line in f:
        lines += 1
        chars += len(line.strip())

print("行数:", lines)
print("字数:", chars)