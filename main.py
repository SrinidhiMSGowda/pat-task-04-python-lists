"""Task 4 - List, Tuple and Dictionary problems."""

from itertools import combinations

NUMBERS = [10, 501, 22, 37, 100, 999, 87, 351]
TRIPLET_LIST, TRIPLET_TARGET = [10, 20, 30, 9], 59
ZERO_SUM_LIST = [4, 2, -3, 1, 6]


def split_even_odd(numbers):
    """Problem 1: return (evens, odds)."""
    evens = [number for number in numbers if number % 2 == 0]
    odds = [number for number in numbers if number % 2 != 0]
    return evens, odds


def primes(numbers):
    """Problem 2: return (count, list_of_primes)."""
    def is_prime(number):
        """Return True when number is a prime number."""
        if number < 2:
            return False
        if number in (2, 3):
            return True
        if number % 2 == 0:
            return False

        divisor = 3
        while divisor * divisor <= number:
            if number % divisor == 0:
                return False
            divisor += 2
        return True

    prime_list = [number for number in numbers if is_prime(number)]
    return len(prime_list), prime_list


def count_happy_numbers(numbers):
    """Problem 3: return (count, list_of_happy_numbers)."""
    def is_happy(number):
        """Follow the sum-of-squared-digits rule until 1 or a repeat."""
        seen = set()
        while number != 1 and number not in seen:
            seen.add(number)
            number = sum(int(digit) ** 2 for digit in str(number))
        return number == 1

    happy_list = [number for number in numbers if is_happy(number)]
    return len(happy_list), happy_list


def sum_first_last_digit(number):
    """Problem 4: return first digit + last digit."""
    digits = str(abs(int(number)))
    return int(digits[0]) + int(digits[-1])


def coin_combinations(target=10, coins=(1, 2, 5, 10)):
    """Problem 5: return all ways to make target."""
    ways = []

    def build_combinations(index, remaining, counts):
        """Work through the coins one by one and store every valid count."""
        if index == len(coins):
            if remaining == 0:
                ways.append(tuple(counts))
            return

        coin = coins[index]
        for count in range(remaining // coin + 1):
            counts.append(count)
            build_combinations(index + 1, remaining - count * coin, counts)
            counts.pop()

    build_combinations(0, target, [])
    return ways


def common_in_three(list_a, list_b, list_c):
    """Problem 6: return items present in all three lists."""
    return [item for item in list_a if item in list_b and item in list_c]


def first_non_repeating(items):
    """Problem 7: return the first element that appears once."""
    frequencies = {}
    for item in items:
        frequencies[item] = frequencies.get(item, 0) + 1

    for item in items:
        if frequencies[item] == 1:
            return item
    return None


def min_in_rotated_sorted(items):
    """Problem 8: return the minimum of a rotated sorted list."""
    if not items:
        return None

    low, high = 0, len(items) - 1
    while low < high:
        middle = (low + high) // 2
        if items[middle] > items[high]:
            low = middle + 1
        elif items[middle] < items[high]:
            high = middle
        else:
            # Duplicates can hide the rotation point, so move in by one.
            high -= 1
    return items[low]


def find_triplet(items, target):
    """Problem 9: return three items that sum to target."""
    for triplet in combinations(items, 3):
        if sum(triplet) == target:
            return list(triplet)
    return None


def has_zero_sum_sublist(items):
    """Problem 10: return (True/False, the zero-sum sub-list if found)."""
    seen_sums = {0: -1}
    running_total = 0

    for index, value in enumerate(items):
        running_total += value
        if running_total in seen_sums:
            start = seen_sums[running_total] + 1
            return True, items[start:index + 1]
        seen_sums[running_total] = index

    return False, []


def main():
    """Run every problem and print the results."""
    print("Problem 1 - Even and Odd Numbers")
    evens, odds = split_even_odd(NUMBERS)
    print(f"Even numbers: {evens}")
    print(f"Odd numbers: {odds}")

    print("\nProblem 2 - Prime Numbers")
    count, values = primes(NUMBERS)
    print(f"Prime numbers: {values}")
    print(f"Count: {count}")

    print("\nProblem 3 - Happy Numbers")
    count, values = count_happy_numbers(NUMBERS)
    print(f"Happy numbers: {values}")
    print(f"Count: {count}")

    print("\nProblem 4 - First and Last Digit Sum")
    print(f"Number: 34567, sum of first and last digit: {sum_first_last_digit(34567)}")

    print("\nProblem 5 - Coin Combinations for Rs. 10")
    ways = coin_combinations()
    for ones, twos, fives, tens in ways:
        print(f"Rs.1 x {ones}, Rs.2 x {twos}, Rs.5 x {fives}, Rs.10 x {tens}")
    print(f"Total combinations: {len(ways)}")

    print("\nProblem 6 - Common Elements in Three Lists")
    common = common_in_three([1, 2, 3, 4], [2, 4, 6, 8], [2, 3, 4, 7])
    print(f"Common elements: {common}")

    print("\nProblem 7 - First Non-Repeating Element")
    unique = first_non_repeating([4, 5, 4, 6, 5, 7])
    if unique is None:
        print("No non-repeating element found.")
    else:
        print(f"First non-repeating element: {unique}")

    print("\nProblem 8 - Minimum in a Rotated Sorted List")
    print(f"Minimum element: {min_in_rotated_sorted([4, 5, 6, 1, 2, 3])}")

    print("\nProblem 9 - Three Numbers with a Given Sum")
    triplet = find_triplet(TRIPLET_LIST, TRIPLET_TARGET)
    if triplet is None:
        print("No triplet adds up to the target.")
    else:
        print(f"Triplet adding up to {TRIPLET_TARGET}: {triplet}")

    print("\nProblem 10 - Sub-list with Zero Sum")
    found, sublist = has_zero_sum_sublist(ZERO_SUM_LIST)
    print(f"Zero-sum sub-list exists: {found}")
    if found:
        print(f"Sub-list: {sublist}")


if __name__ == "__main__":
    main()
