def product_up_to(max_num):
    product = 1
    for i in range(1, max_num + 1):
        product *= i
    return product
