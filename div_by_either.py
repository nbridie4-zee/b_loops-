def div_by_either(n, div1, div2):
    for i in range(1, n + 1):
        if i % div1 == 0 or i % div2 == 0:
            print(i)
            