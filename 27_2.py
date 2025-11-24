with open('27.txt') as f:
    cluster1, cluster2, cluster3 = [], [], []
    for i in f:
        x, y = map(float, i.replace(',', '.').split() )
        if 2 < x < 5 and 6 < y < 12:
            cluster1.append((x, y))
        elif -1 < x < 3 and -1 < y < 4:
            cluster2.append((x, y))
        else:
            cluster3.append((x, y))
def centr(cluster):
    x_centr, y_centr, minim = 0, 0, float('inf')
    for i, (x1, y1) in enumerate(cluster):
        res = 0
        for x2, y2 in cluster:
            res += ( (x2 - x1) ** 2 + (y2 - y1) ** 2 ) ** 0.5
        if res < minim:
            minim = res
            x_centr, y_centr = x1, y1
    return x_centr, y_centr
x1, y1 = centr(cluster1)
x2, y2 = centr(cluster2)
x3, y3 = centr(cluster3)
print((x1 + x2 + x3)/ 3 * 10000, (y1 + y2 + y3) / 3 * 10000)
