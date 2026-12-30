def last_n_items(items, n):
    """Return the last n items of a list."""
    result = []
    start = max(len(items) - n, 0)
    for i in range(start, len(items)):
        result.append(items[i])
    return result


if __name__ == "__main__":
    numbers = [10, 20, 30, 40, 50]
    print(last_n_items(numbers, 2))  # expected: [40, 50]
    print(last_n_items(numbers, 5))  # expected: all five
