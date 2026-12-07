"""
BASELINE (unoptimized) application.
Deliberately contains common Python performance anti-patterns so they can be
profiled, fixed in app_optimized.py and compared.
"""


# 1. O(n^2) duplicate detection: membership test on a list
def find_duplicate_ids(ids):
    seen = []
    dups = []
    for x in ids:
        if x in seen:                 # linear scan every time
            if x not in dups:         # another linear scan
                dups.append(x)
        else:
            seen.append(x)
    return sorted(dups)


# 2. O(customers * records): re-scans the whole data set for each customer
def aggregate_sales_by_customer(records):
    customers = []
    for r in records:
        if r["customer"] not in customers:
            customers.append(r["customer"])
    totals = {}
    for c in customers:
        total = 0
        for r in records:
            if r["customer"] == c:
                total += r["amount_cents"]
        totals[c] = total
    return totals


# 3. Selection by repeated max-scan + list.remove
def top_k_customers(totals, k=10):
    items = list(totals.items())
    result = []
    for _ in range(k):
        best = items[0]
        for it in items:
            if it[1] > best[1] or (it[1] == best[1] and it[0] < best[0]):
                best = it
        result.append(best)
        items.remove(best)
    return result


# 4. Word frequency using a list of [word, count] pairs (linear lookup)
def word_frequency(records):
    freq = []
    for r in records:
        for w in r["note"].split():
            found = False
            for pair in freq:
                if pair[0] == w:
                    pair[1] += 1
                    found = True
                    break
            if not found:
                freq.append([w, 1])
    freq.sort(key=lambda p: (-p[1], p[0]))
    return [(w, c) for w, c in freq]


# 5. Repeated string concatenation inside a loop
def build_report(records, limit=5000):
    report = ""
    for r in records[:limit]:
        report = report + "id=" + str(r["id"]) + ",customer=" + r["customer"] \
                 + ",amount=" + str(r["amount_cents"] / 100) + "\n"
    return report


# 6. Naive primality: trial division by every number below n
def count_primes(limit):
    count = 0
    for n in range(2, limit):
        is_prime = True
        for d in range(2, n):
            if n % d == 0:
                is_prime = False
                break
        if is_prime:
            count += 1
    return count


# 7. Exponential-time recursion without memoization
def fib(n):
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)


# 8. Pure-Python triple loop with repeated indexing
def matrix_multiply(A, B):
    n, m, p = len(A), len(B), len(B[0])
    C = [[0] * p for _ in range(n)]
    for i in range(n):
        for j in range(p):
            for k in range(m):
                C[i][j] = C[i][j] + A[i][k] * B[k][j]
    return C


def run_pipeline(records, ids, prime_limit=20000, fib_n=27, mat=None):
    """End-to-end workload used for profiling and benchmarking."""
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
