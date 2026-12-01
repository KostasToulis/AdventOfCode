

with open('input.txt', 'r') as file:
    input_data = file.readlines()
    input_data = [line.strip() for line in input_data]

hashes = dict()

for line in input_data:
    if (line in hashes.keys()):
        hashes[line] += 1
    else:
        hashes.update({line: 1})

sorted_by_values = dict(sorted(hashes.items(), key=lambda item: item[1], reverse=True))

top_three = list(sorted_by_values.items())[:3]
mult = (int)(top_three[0][0])*(int)(top_three[1][0])*(int)(top_three[2][0])
print(mult)
