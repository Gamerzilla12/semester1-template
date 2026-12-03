ids = {}
with open("input.txt", "r", encoding="utf-8") as file:
    for line in file:
        # .strip() removes the trailing newline character (\n)
        id = line.strip()
        if id in ids:
            ids[id] = ids[id] + 1
        else:
            ids[id] = 1
    sorted = list(dict(sorted(ids.items(), key=lambda item: item[1], reverse=True)).keys())
    
    acc = 1
    for k in sorted[:3]:
        acc *= int(k)
    print(acc)
