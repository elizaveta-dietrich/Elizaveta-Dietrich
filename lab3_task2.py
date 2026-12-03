def find_common_participants(first_group, second_group, separator=","):
    first = set(first_group.split(separator))
    second = set(second_group.split(separator))
    common = first.intersection(second)
    common.discard("")
    return sorted(common)


if __name__ == "__main__":
    print(find_common_participants("Петров,Иванов,Орлов", "Орлов,Иванов"))
    print(find_common_participants("Петров;Иванов;Орлов", "Орлов;Иванов", ";"))
