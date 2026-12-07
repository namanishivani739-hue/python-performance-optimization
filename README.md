# Week 4 - Performance Optimization in Python Applications

Self-contained project (Python 3.8+, standard library only; matplotlib optional for charts).

| File | Purpose |
|---|---|
| `app_original.py` | Baseline code with 8 deliberate performance anti-patterns |
| `app_optimized.py` | Optimized version, same function names and identical output |
| `data_gen.py` | Seeded synthetic data generator (no external input files) |
| `test_app.py` | 9 unit tests: original vs optimized outputs must match |
| `benchmark.py` | cProfile + timing (best of 5) + tracemalloc |
| `make_charts.py` | Builds charts from the benchmark JSON |
| `results/` | `profile_original.txt`, `profile_optimized.txt`, `benchmark_results.json`, charts |
| `Week4_Performance_Optimization_Report.docx` | Detailed report (the file to upload on the portal) |

## Run
```
python -m unittest test_app -v
python benchmark.py
python make_charts.py
```

## Headline result
End-to-end pipeline: ~0.93 s -> ~0.055 s (about 17x faster, ~94% less time), identical output.
