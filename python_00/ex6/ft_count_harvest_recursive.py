def helper(day, total):
    if day > total:
        return
    print("Day %d" % day)
    helper(day + 1, total)


def ft_count_harvest_recursive():
    total = int(input("Days until harvest: "))
    helper(1, total)
    print("Harvest time!")
