distance_matrix = {'r': {'r': 6, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}, 
                   'o': {'r': 5, 'o': 6, 'y': 1, 'g': 2, 'b': 3, 'v': 4},
                   'y': {'r': 4, 'o': 5, 'y': 6, 'g': 1, 'b': 2, 'v': 3},
                   'g': {'r': 3, 'o': 4, 'y': 5, 'g': 6, 'b': 1, 'v': 2},
                   'b': {'r': 2, 'o': 3, 'y': 4, 'g': 5, 'b': 6, 'v': 1},
                   'v': {'r': 1, 'o': 2, 'y': 3, 'g': 4, 'b': 5, 'v': 6}}

with open('input.txt', 'r') as file:
    input_data = file.read()

dist = 0
cur = 'r'

counts = {'r': 0, 'o': 0, 'y': 0, 'g': 0, 'b': 0, 'v': 0}
for char in input_data:
    if char == '\n': 
        break
    counts[char] += 1

new_input = ['r' for i in range(counts['r'])] + ['v' for i in range(counts['v'])] + ['b' for i in range(counts['b'])] + ['g' for i in range(counts['g'])] + ['y' for i in range(counts['y'])] + ['o' for i in range(counts['o'])]

for char in new_input:
    next = char
    if next == '\n': 
        break
    dist += distance_matrix[cur][next]
    cur = next

print(dist)