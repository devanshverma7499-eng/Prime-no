L = [2, 4, 7, 9, 11, 15, 17]

for x in L:
    count = 0

    for i in range(1, x + 1):
        if x % i == 0:
            count = count + 1

    if count == 2:
        print(x, "Prime")
    else:
        print(x, "Not Prime")