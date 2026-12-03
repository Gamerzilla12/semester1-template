ids = {}
with open("input.txt", "r", encoding="utf-8") as file:
    for line in file:
        # .strip() removes the trailing newline character (\n)
        program = line.strip()


position = 'r'
program = 'roygbv'
pattern = list('roygbvr')
for i in program:
    #print(i)
    if i == position:
        print('moved 6')
    else:
        counted = 0
        for j in pattern:
            if i == j:
                return counted