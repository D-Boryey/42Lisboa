def print_days(days):
    if int(days) > 1:
        print_days(int(days) - 1)
    print("Day ", days)


def ft_count_harvest_recursive():
    days = input("Days until harvest: ")
    print_days(days)
    print("Harvest time!")
