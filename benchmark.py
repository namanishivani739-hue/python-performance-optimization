"""Profiles and benchmarks original vs optimized code.
Run:  python benchmark.py
Outputs go to ./results/
"""
import cProfile
import io
import json
import platform
import pstats
import random
import statistics
import time
import tracemalloc

import app_original as orig
import app_optimized as opt
from data_gen import generate_records, generate_id_list

RESULTS = "results"
REPEATS = 5

records = generate_records(20000, 300)
ids = generate_id_list(6000)
rnd = random.Random(5)
MAT = [[rnd.randint(0, 9) for _ in range(120)] for _ in range(120)]
totals = orig.aggregate_sales_by_customer(records)

# (label, function name, args)
CASES = [
    ("find_duplicate_ids (6,000 ids)", "find_duplicate_ids", (ids,)),
    ("aggregate_sales_by_customer (20,000 rows)", "aggregate_sales_by_customer", (records,)),
    ("top_k_customers (k=10 of 300)", "top_k_customers", (totals, 10)),
    ("word_frequency (5,000 rows)", "word_frequency", (records[:5000],)),
    ("build_report (5,000 lines)", "build_report", (records,)),
    ("count_primes (limit 20,000)", "count_primes", (20000,)),
    ("fib(27)", "fib", (27,)),
    ("matrix_multiply (120x120)", "matrix_multiply", (MAT, MAT)),
]


def timed(fn, args, repeats=REPEATS):
    times = []
    for _ in range(repeats):
        if hasattr(fn, "cache_clear"):
            fn.cache_clear()          # fair test: no warm cache
        t0 = time.perf_counter()
        fn(*args)
        times.append(time.perf_counter() - t0)
    return min(times), statistics.median(times)


def peak_mem(fn, args):
    if hasattr(fn, "cache_clear"):
        fn.cache_clear()
    tracemalloc.start()
    fn(*args)
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return peak / 1024


def profile(module, path):
    pr = cProfile.Profile()
    pr.enable()
    module.run_pipeline(records, ids, 20000, 27, MAT)
    pr.disable()
    s = io.StringIO()
    pstats.Stats(pr, stream=s).sort_stats("cumulative").print_stats(14)
    with open(path, "w") as f:
        f.write(s.getvalue())
    return s.getvalue()


def main():
    rows = []
    for label, name, args in CASES:
        fo, fn_ = getattr(orig, name), getattr(opt, name)
        o_min, o_med = timed(fo, args)
        n_min, n_med = timed(fn_, args)
        o_mem, n_mem = peak_mem(fo, args), peak_mem(fn_, args)
        rows.append({
            "case": label, "orig_ms": o_min * 1000, "opt_ms": n_min * 1000,
            "orig_median_ms": o_med * 1000, "opt_median_ms": n_med * 1000,
            "speedup": o_min / n_min if n_min else float("inf"),
            "improvement_pct": (1 - n_min / o_min) * 100,
            "orig_mem_kb": o_mem, "opt_mem_kb": n_mem,
        })
        print(f"{label:46s} {o_min*1000:10.2f} ms -> {n_min*1000:8.3f} ms  "
              f"({rows[-1]['speedup']:.1f}x)")

    # end-to-end pipeline
    pipe_args = (records, ids, 20000, 27, MAT)
    po, _ = timed(orig.run_pipeline, pipe_args, 3)
    opt.fib.cache_clear()
    pn, _ = timed(opt.run_pipeline, pipe_args, 3)
    total = {"orig_s": po, "opt_s": pn, "speedup": po / pn,
             "improvement_pct": (1 - pn / po) * 100}
    print(f"\nEND-TO-END pipeline: {po:.3f}s -> {pn:.4f}s  ({total['speedup']:.1f}x, "
          f"{total['improvement_pct']:.2f}% faster)")

    assert orig.run_pipeline(*pipe_args) == opt.run_pipeline(*pipe_args), "outputs differ!"
    print("Output check: optimized pipeline result == original pipeline result")

    profile(orig, f"{RESULTS}/profile_original.txt")
    profile(opt, f"{RESULTS}/profile_optimized.txt")

    meta = {"python": platform.python_version(), "platform": platform.platform(),
            "repeats": REPEATS, "timer": "time.perf_counter (best of N)"}
    with open(f"{RESULTS}/benchmark_results.json", "w") as f:
        json.dump({"meta": meta, "functions": rows, "pipeline": total}, f, indent=2)


if __name__ == "__main__":
    main()
