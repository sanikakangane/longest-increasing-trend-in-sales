"""
main.py
Case Study No. 43: Longest Increasing Trend in Sales

Two ways to find the Longest Strictly Increasing Subsequence (LIS):
1. Basic Dynamic Programming  -> O(n^2)
2. Tails array + Binary Search -> O(n log n)

Both functions return (length, one valid LIS).
"""

from bisect import bisect_left


# ---------------------------------------------------------------
# Approach 1: Basic Dynamic Programming  (O(n^2) time, O(n) space)
# ---------------------------------------------------------------
def lis_dp(sales):
    n = len(sales)

    # Empty input: nothing to find
    if n == 0:
        return 0, []

    # lis_length[i] = length of the longest increasing subsequence ENDING at index i
    lis_length = [1] * n
    # parent[i] = index of the previous element in that subsequence (-1 means none)
    parent = [-1] * n

    for i in range(n):
        for j in range(i):
            # strictly increasing: sales[j] must be SMALLER than sales[i]
            if sales[j] < sales[i] and lis_length[j] + 1 > lis_length[i]:
                lis_length[i] = lis_length[j] + 1
                parent[i] = j

    # Find the index where the longest subsequence ends
    best_end = 0
    for i in range(n):
        if lis_length[i] > lis_length[best_end]:
            best_end = i

    # Rebuild the subsequence by following parent links backwards
    result = []
    current = best_end
    while current != -1:
        result.append(sales[current])
        current = parent[current]
    result.reverse()  # we collected it backwards

    return lis_length[best_end], result


# ---------------------------------------------------------------
# Approach 2: Tails array + Binary Search  (O(n log n) time, O(n) space)
# ---------------------------------------------------------------
def lis_binary_search(sales):
    n = len(sales)

    if n == 0:
        return 0, []

    # tails[k]         = smallest possible last VALUE of an increasing subsequence of length k+1
    # tails_index[k]   = the INDEX in sales where that value sits
    # parent[i]        = index of the element before sales[i] in its subsequence
    tails = []
    tails_index = []
    parent = [-1] * n

    for i in range(n):
        value = sales[i]

        # bisect_left finds the first position where tails[pos] >= value.
        # This replaces equal values, so duplicates are NOT counted (strictly increasing).
        pos = bisect_left(tails, value)

        if pos == len(tails):
            # value is bigger than everything: extend the subsequence
            tails.append(value)
            tails_index.append(i)
        else:
            # value gives a smaller tail for this length: replace
            tails[pos] = value
            tails_index[pos] = i

        # Remember the previous element (the tail of length pos)
        if pos > 0:
            parent[i] = tails_index[pos - 1]

    # Rebuild the subsequence starting from the tail of the longest length
    result = []
    current = tails_index[-1]
    while current != -1:
        result.append(sales[current])
        current = parent[current]
    result.reverse()

    return len(tails), result


# ---------------------------------------------------------------
# Validation helper
# ---------------------------------------------------------------
def is_valid_subsequence(sales, subsequence):
    """True if 'subsequence' is strictly increasing AND appears in 'sales' in order."""
    # Check 1: strictly increasing
    for k in range(1, len(subsequence)):
        if subsequence[k - 1] >= subsequence[k]:
            return False

    # Check 2: it is a subsequence (same order, gaps allowed)
    position = 0
    for value in sales:
        if position < len(subsequence) and value == subsequence[position]:
            position += 1
    return position == len(subsequence)


def check_input(sales):
    """Basic input validation: must be a list of numbers."""
    if not isinstance(sales, list):
        raise TypeError("Sales data must be a list.")
    for value in sales:
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError("Every sales value must be a number: " + str(value))


# ---------------------------------------------------------------
# Demo
# ---------------------------------------------------------------
if __name__ == "__main__":
    sales_data = [10, 9, 2, 5, 3, 7, 101, 18]
    check_input(sales_data)

    print("Daily sales:", sales_data)

    length1, seq1 = lis_dp(sales_data)
    print("\n[DP O(n^2)]")
    print("LIS length :", length1)
    print("LIS found  :", seq1)
    print("Valid?     :", is_valid_subsequence(sales_data, seq1))

    length2, seq2 = lis_binary_search(sales_data)
    print("\n[Tails + Binary Search O(n log n)]")
    print("LIS length :", length2)
    print("LIS found  :", seq2)
    print("Valid?     :", is_valid_subsequence(sales_data, seq2))

    print("\nBoth lengths equal?", length1 == length2)
