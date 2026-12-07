"""
OPTIMIZED application - same public functions and identical results as
app_original.py, but using better algorithms / data structures.
"""
import heapq
from collections import Counter, defaultdict
from functools import lru_cache


# 1. set-based detection: O(n) average
def find_duplicate_ids(ids):
    seen = set()
    dups = set()
    for x in ids:
        if x in seen:
            dups.add(x)
        else:
            seen.add(x)
    return sorted(dups)


# 2. single pass with defaultdict: O(n)
def aggregate_sales_by_customer(records):
    totals = defaultdict(int)
    for r in records:
        totals[r["customer"]] += r["amount_cents"]
    return dict(totals)


# 3. heapq.nlargest: O(n log k); key keeps the same tie-break (name asc)
def top_k_customers(totals, k=10):
    return heapq.nlargest(k, totals.items(), key=lambda it: (it[1], _neg(it[0])))


class _neg:
    """Reverses string ordering so ties resolve to the alphabetically-first name."""
    __slots__ = ("s",)

    def __init__(self, s):
        self.s = s

    def __lt__(self, other):
        return self.s > other.s

    def __eq__(self, other):
        return self.s == other.s


# 4. collections.Counter (C-accelerated hashing)
def word_frequency(records):
    counter = Counter()
    for r in records:
        counter.update(r["note"].split())
    return sorted(counter.items(), key=lambda p: (-p[1], p[0]))


# 5. build list of pieces, join once
def build_report(records, limit=5000):
    parts = [f"id={r['id']},customer={r['customer']},amount={r['amount_cents'] / 100}\n"
             for r in records[:limit]]
    return "".join(parts)


# 6. Sieve of Eratosthenes: O(n log log n)
def count_primes(limit):
    if limit < 3:
        return 0
    sieve = bytearray([1]) * limit
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(limit ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = bytearray(len(range(i * i, limit, i)))
    return sum(sieve)


# 7. memoization turns O(2^n) into O(n)
@lru_cache(maxsize=None)
def fib(n):
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)


# 8. transpose once, use zip + sum (C-level inner loop)
def matrix_multiply(A, B):
    Bt = list(zip(*B))
    return [[sum(a * b for a, b in zip(row, col)) for col in Bt] for row in A]


def run_pipeline(records, ids, prime_limit=20000, fib_n=27, mat=None):
    out = {}
    out["duplicates"] = find_duplicate_ids(ids)
    totals = aggregate_sales_by_customer(records)
    out["top10"] = top_k_customers(totals, 10)
    out["words"] = word_frequency(records[:5000])[:5]
    out["report_len"] = len(build_report(records))
    out["primes"] = count_primes(prime_limit)
    out["fib"] = fib(fib_n)
    if mat is not None:
        C = matrix_multiply(mat, mat)
        out["mat_trace"] = sum(C[i][i] for i in range(len(C)))
    return out
