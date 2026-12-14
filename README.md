# Task 4: Lists, tuples and dictionaries
Doc: https://docs.google.com/document/d/1xPMnqq-Wqo-uWQjjVopSiE3T-AZsIoCm3X23Q-OxusQ/edit

Use the list `[10, 501, 22, 37, 100, 999, 87, 351]` for problems 1–3.
1. Split the list into an even-number list and an odd-number list.
2. Count the primes and collect them in a new list.
3. Count how many are Happy Numbers.
4. Sum the first and last digit of an integer.
5. List every way to make Rs. 10 from Rs. 1, 2, 5 and 10 coins.
6. Find the items that appear in all three of three lists (make up your own lists).
7. Find the first element that does not repeat in a list of integers.
8. Find the minimum in a rotated sorted list.
9. In `[10, 20, 30, 9]`, find three numbers that add up to `59`.
10. Check whether `[4, 2, -3, 1, 6]` has a sub-list that sums to zero.

Submit: GitHub repo with `main.py`.

## Run
```bash
python3 main.py
pip install pylint && pylint main.py
```

## Status
- All 10 problems are implemented and print labelled results.
- Verified outputs include primes `[37]`, happy numbers `[10, 100]`, 11 coin combinations, triplet `[20, 30, 9]` and zero-sum sub-list `[2, -3, 1]`.
- Empty lists and "no result" cases are handled.
- `pylint main.py` gives **10.00/10**.

## Rules (from the task doc)
- [ ] All code in `main.py`, new GitHub repo, submit the repo URL
- [ ] Written by you - AI tools are forbidden (zero marks if detected)
- [ ] Proper comments, clean code
- [ ] `pylint main.py` passes cleanly
