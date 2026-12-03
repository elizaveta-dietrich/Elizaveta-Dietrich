def find_index(items, target):
    for index, item in enumerate(items):
        if item == target:
            return index
    return None


if __name__ == "__main__":
    products = ["краска", "кисть", "валик", "кисть"]
    for product in ["кисть", "грунтовка"]:
        print(product, find_index(products, product), sep=": ")
