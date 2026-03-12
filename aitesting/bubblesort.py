def bubble_sort(iterable, *, ascending=True):
    """Return a new list with the elements of `iterable` sorted using bubble sort.

    Parameters
    - iterable: an iterable of comparable items
    - ascending: whether to sort in ascending order (default True)

    Returns a new list; original iterable is not modified.

    Raises TypeError if items are not mutually comparable.
    """
    # Create a list copy so we don't modify the original
    data = list(iterable)
    n = len(data)
    # Bubble sort: repeatedly pass through the list and swap adjacent elements
    if n < 2:
        return data

    swapped = True
    # Use the classic algorithm with optimization to stop early when sorted
    while swapped:
        swapped = False
        for i in range(1, n):
            try:
                left = data[i - 1]
                right = data[i]
                should_swap = (left > right) if ascending else (left < right)
            except TypeError:
                # Re-raise with a clearer message
                raise TypeError("Elements are not comparable for sorting")

            if should_swap:
                data[i - 1], data[i] = data[i], data[i - 1]
                swapped = True
        # After each pass the largest/smallest element is at the end; shrink n
        n -= 1
    return data

