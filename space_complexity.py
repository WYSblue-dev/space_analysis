"""
Exercise: Space Analysis
Module 2 — Advanced Python & Data Handling
Estimated time: 30 minutes

Objective: Classify the space complexity of four functions, then implement
two approaches to finding duplicate emails and compare their memory trade-offs.
"""

import random
import time

# ============================================================
# PART 1 — Classify Space Complexity
# For each function, fill in the Space O and explain why.
# ============================================================


def reverse_string(s):
    # I actually forgot about this reverse slicing syntax
    return s[::-1]


# TODO: What is the space complexity of reverse_string? Why?
# Space O: O(n)
# Reason: If the str was a million or five elements(letters). This returns
# the same str but in reverse. Input is the same as the output. Double mem


def count_letters(text):
    freq = {}
    for ch in text:
        # if the character doesn't exist it will. Uses the key assignment with
        # a counter to assign a values to the letter.
        freq[ch] = freq.get(ch, 0) + 1
    return freq  # returns the new dictionary(unique letter with freq.)


# TODO: What is the space complexity of count_letters? Why?
#       Hint: the dict grows based on how many UNIQUE characters appear.
# Space O: O(n)
# Reason: I'm gonna go with O(n). I say this becaue the input
# does grow into another data structure but is really a fraction of what it
# could be. This felt tricky. The dictionary grows by unique characters and
# then with a fixed int value.


def matrix_identity(n):
    matrix = [[0] * n for _ in range(n)]
    for i in range(n):
        # interative list element at specified index name value assigned 1
        matrix[i][i] = 1
    # return a extensive data set in comparison to first
    return matrix


# testing
# num = 29
# mi = matrix_identity(num)
# print(mi)
# print(len(mi[0]))

# TODO: What is the space complexity of matrix_identity? Why?
# Space O: O(n**2)
# Reason: The data input vs. output is drastically bigger depending on the
# integer entered. Making for massive memory usage.


def running_sum(numbers):
    total = 0
    for x in numbers:
        # only uses 2 variables.
        total += x
    # returns variable
    return total


# TODO: What is the space complexity of running_sum? Why?
#       Hint: how many variables does this function create, regardless of input size?
# Space O: O(1)
# Reason: Only uses 2 variables in a iteration loop. Returns a singular value


# ============================================================
# PART 2 — Duplicate Email Detection
# Implement both approaches, then answer the RAM question below.
# ============================================================

# --- Sample data ---
# constant
NUM_EMAILS = 10_000
# what is seed?
random.seed(42)
# domain names
domains = ["gmail.com", "yahoo.com", "outlook.com", "company.com"]
# list comprehension to create unique emails(8_000) to be exact
unique_emails = [f"user{i}@{domains[i % len(domains)]}" for i in range(8_000)]
# helper name assigned the list of 2_000 unique emails at random(uses with
# replacement) meaning that a existing value can replace another but not add
# new ones. I read a book that explained this to me with classical ML models.
# random forest to be exact. Using bootstrapping and then later random feature
# selection.
_dupes = random.choices(unique_emails, k=2_000)
# adds the dupicates to the uniques with concatanation.
all_emails = unique_emails + _dupes
# shffles the elements of the name all_emails
random.shuffle(all_emails)


# ---- Approach 1: Set-based -----------------------------------------------
# Time:  O(n)   — one pass; set add/lookup are O(1) average
# Space: O(n)   — the set can hold up to n email strings
def find_duplicates_set(emails):
    """Return a set of email addresses that appear more than once.

    Uses O(n) extra space (a 'seen' set + a 'duplicates' set).
    """
    duplicates = set()
    seen = set()
    for email in emails:
        if email in seen:
            duplicates.add(email)
        else:
            seen.add(email)
    return duplicates
    # TODO: Implement using two sets: 'seen' and 'duplicates'.
    # Loop through emails once. If an email is already in 'seen', add it
    # to 'duplicates'. Otherwise add it to 'seen'. Return 'duplicates'.


# ---- Approach 2: Sort-and-scan -------------------------------------------
# Time:  O(n log n) — dominated by the sort step
# Space: O(1) extra — no hash table, just scan adjacent sorted elements
def find_duplicates_sort(emails):
    """Return a set of email addresses that appear more than once.

    Uses O(1) extra space (beyond the sorted copy Python must create).
    """
    dupe_emails = set()
    sorted_emails = sorted(emails)
    for i in range(1, len(sorted_emails)):
        # since sorted i - 1 checks against previous iteration of comparison
        if sorted_emails[i] == sorted_emails[i - 1]:
            # adds to set
            dupe_emails.add(sorted_emails[i])
    return dupe_emails
    # TODO: Implement by:
    # 1. sorted_emails = sorted(emails)
    # 2. Loop from index 1 to the end.
    # 3. If sorted_emails[i] == sorted_emails[i - 1], it's a duplicate.
    # 4. Return a set of all duplicates found.


# ============================================================
# TODO: Answer this question as a comment below.
# Which approach would you choose if you only had 4 GB of RAM?
# Which would you choose if you had 64 GB?
# Why?
# ============================================================
# 4 GB RAM  → I would choose O(1) because that means the memory usage is
# constant. The function or method will never change in the aspect of how it
# uses memory preventing crashes on low ram machines. So in our case the
# sort and scan function as it is only coping a list of the same length
# once internally with sorted and then removing the duplicates. This is a very
# fixed output of double the input or less as far as memory is concerned.

# 64 GB RAM → I would choose O(n) because the system can handle double the
# output efficiently. We could even maybe consider using O(n**2) but that over
# time may not be the best solution and should be used with extreme caution.
# only if severe constraints are in place. In our particular approach I would
# use the set version as it is faster. We may be using more memory but we have
# the flexibility here for such a thing.


def benchmark(func, data, label):
    start = time.time()
    result = func(data)
    elapsed = (time.time() - start) * 1000
    return result, elapsed


if __name__ == "__main__":
    print("=" * 60)
    print(f"Duplicate Email Detection ({NUM_EMAILS:,} emails)")
    print("=" * 60)

    dupes_set, t_set = benchmark(find_duplicates_set, all_emails, "set")
    dupes_sort, t_sort = benchmark(find_duplicates_sort, all_emails, "sort")

    print(
        f"  Set approach    : {len(dupes_set) if dupes_set else 'not implemented':>5} duplicates  {t_set:.3f} ms"
    )
    print(
        f"  Sort+scan       : {len(dupes_sort) if dupes_sort else 'not implemented':>5} duplicates  {t_sort:.3f} ms"
    )
    if dupes_set and dupes_sort:
        print(f"  Both agree      : {dupes_set == dupes_sort}")
