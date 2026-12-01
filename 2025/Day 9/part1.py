

if __name__ == '__main__':
    with open('input.txt', 'r') as file:
        input_data = file.readlines()

    data = [line.split(',') for line in input_data]
    data = [[int(item) for item in line] for line in data]
    max_area = 0
    for i in data:
        for j in data:
            if i == j:
                continue
            length = abs(i[0] - j[0] + 1)
            width = abs(i[1] - j[1] + 1)
            area = length * width
            if area > max_area:
                max_area = area
    print(max_area)