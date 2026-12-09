"""
test_cases.py
Runs 12 test cases on both algorithms and prints PASS / FAIL.
Expected LIS lengths were worked out by hand.
"""

from main import lis_dp, lis_binary_search, is_valid_subsequence

# Each test: (name, sales list, expected LIS length)
test_cases = [
    ("1. Empty list",                 [],                               0),
    ("2. Single element",             [5],                              1),
    ("3. Already sorted",             [1, 2, 3, 4, 5],                  5),
    ("4. Reverse sorted",             [5, 4, 3, 2, 1],                  1),
    ("5. All duplicates",             [7, 7, 7, 7, 7],                  1),
    ("6. Duplicate-heavy",            [1, 2, 2, 2, 3, 3, 4],            4),
    ("7. Negative values",            [-5, -10, -3, -8, -1],            3),
    ("8. Mixed negative/positive",    [-2, 5, -1, 0, 3, -4, 8],         5),
    ("9. Classic example",            [10, 9, 2, 5, 3, 7, 101, 18],     4),
    ("10. Two elements increasing",   [1, 2],                           2),
    ("11. Two elements decreasing",   [2, 1],                           1),
    ("12. Zig-zag sales",             [1, 3, 2, 4, 3, 5],               4),
]


def run_one_algorithm(algorithm, sales, expected_length):
    """Returns True only if length is right AND the subsequence is valid and the right size."""
    length, subsequence = algorithm(sales)
    length_ok = (length == expected_length)
    size_ok = (len(subsequence) == length)
    valid_ok = is_valid_subsequence(sales, subsequence)
    return length_ok and size_ok and valid_ok, length, subsequence


def run_all_tests():
    passed = 0
    for name, sales, expected in test_cases:
        ok1, len1, seq1 = run_one_algorithm(lis_dp, sales, expected)
        ok2, len2, seq2 = run_one_algorithm(lis_binary_search, sales, expected)
        same_length = (len1 == len2)

        if ok1 and ok2 and same_length:
            result = "PASS"
            passed += 1
        else:
            result = "FAIL"

        print(name)
        print("   Input    :", sales)
        print("   Expected :", expected)
        print("   DP       :", len1, seq1)
        print("   Binary   :", len2, seq2)
        print("   Result   :", result)
        print()

    print("Summary:", passed, "of", len(test_cases), "tests passed.")
    return passed == len(test_cases)


if __name__ == "__main__":
    run_all_tests()
