def average_score(scores):
    """Return the average of a list of scores, or 0 if it is empty."""
    if not scores:
        return 0
    total = 0
    for score in scores:
        total += score
    return total / len(scores)


if __name__ == "__main__":
    print(average_score([80, 90, 100]))  # expected: 90.0
    print(average_score([]))  # expected: 0
