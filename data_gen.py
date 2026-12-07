"""Deterministic synthetic data generator (no external input files needed)."""
import random

PRODUCTS = ["laptop", "phone", "tablet", "monitor", "keyboard", "mouse",
            "camera", "printer", "router", "speaker"]
WORDS = ["python", "profile", "optimize", "loop", "memory", "cache", "speed",
         "data", "list", "dict", "set", "sort", "heap", "index", "query",
         "report", "test", "bench", "code", "fast", "slow", "bottleneck"]


def generate_records(n=20000, n_customers=300, seed=42):
    """Return a list of transaction dicts. Amounts are integer cents."""
    rnd = random.Random(seed)
    records = []
    for i in range(n):
        records.append({
            "id": i,
            "customer": f"cust_{rnd.randint(1, n_customers):04d}",
            "product": rnd.choice(PRODUCTS),
            "amount_cents": rnd.randint(500, 250000),
            "note": " ".join(rnd.choice(WORDS) for _ in range(6)),
        })
    return records


def generate_id_list(n=6000, seed=7):
    """IDs with deliberate duplicates, used for the duplicate-finder."""
    rnd = random.Random(seed)
    return [rnd.randint(0, int(n * 0.8)) for _ in range(n)]
