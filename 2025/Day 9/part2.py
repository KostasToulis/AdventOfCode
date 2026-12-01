import numpy as np
import collections

if __name__ == '__main__':
    with open('sample.txt', 'r') as file:
        input_data = file.readlines()

    data = [line.split(',') for line in input_data]
    data = [[int(item) for item in line] for line in data]

    print(data)
    # print the max of first column

    grid = np.full((max(data[:][0])+2, max(data[:][1])+2), '.', dtype=str)

    for row in data:
        grid[row[1]][row[0]] = '#'

    x = dict()
    y = dict()
    for row in data:
        if row[0] in y.keys():
            y[row[0]].append(row[1])
        else:
            y[row[0]] = [row[1]]

        if row[1] in x.keys():
            x[row[1]].append(row[0])
        else:
            x[row[1]] = [row[0]]

    for i in x.keys():
        x[i] = sorted(x[i])
    for i in y.keys():
        y[i] = sorted(y[i])

    for i in x.keys():

    print(grid)

    #
    # d = collections.OrderedDict(sorted(x.items()))
    #
    # reversed_d = collections.OrderedDict(reversed(list(d.items())))
    #
    # max_area = 0
    # max_c1 = None
    # max_c2 = None
    # for i in d.keys():
    #     for j in d[i]:
    #         c1 = (i, j)
    #         for m in reversed_d.keys():
    #             # if m <= i:
    #             #     break
    #             for (_, n) in enumerate(reversed_d[m]):
    #                 if _ == 0 and n > j:
    #                     break
    #                 if n < j:
    #                     continue
    #                 c2 = (m, n)
    #
    #                 length = abs(c1[1] - c2[1]) + 1
    #                 width = abs(c1[0] - c2[0]) + 1
    #                 area = length * width
    #                 if area > max_area:
    #                     max_area = area
    #                     max_c1 = c1
    #                     max_c2 = c2
    #
    # print(max_c1, max_c2)
    # print(max_area)

