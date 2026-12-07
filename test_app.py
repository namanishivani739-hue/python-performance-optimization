"""Automated tests: optimized code must give identical results to the original."""
import random
import unittest

import app_original as orig
import app_optimized as opt
from data_gen import generate_records, generate_id_list


class TestEquivalence(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.records = generate_records(3000, 80, seed=1)
        cls.ids = generate_id_list(1500, seed=2)

    def test_duplicates(self):
        self.assertEqual(orig.find_duplicate_ids(self.ids), opt.find_duplicate_ids(self.ids))
        self.assertEqual(opt.find_duplicate_ids([]), [])
        self.assertEqual(opt.find_duplicate_ids([1, 2, 3]), [])
        self.assertEqual(opt.find_duplicate_ids([5, 5, 5, 2, 2]), [2, 5])

    def test_aggregate(self):
        self.assertEqual(orig.aggregate_sales_by_customer(self.records),
                         opt.aggregate_sales_by_customer(self.records))

    def test_top_k_with_ties(self):
        totals = {"b": 10, "a": 10, "c": 30, "d": 5, "e": 10}
        self.assertEqual(orig.top_k_customers(totals, 3), opt.top_k_customers(totals, 3))
        t = orig.aggregate_sales_by_customer(self.records)
        self.assertEqual(orig.top_k_customers(t, 10), opt.top_k_customers(t, 10))

    def test_word_frequency(self):
        self.assertEqual(orig.word_frequency(self.records), opt.word_frequency(self.records))

    def test_report(self):
        self.assertEqual(orig.build_report(self.records, 500), opt.build_report(self.records, 500))

    def test_primes(self):
        for n in (0, 1, 2, 3, 10, 97, 100, 1000, 2500):
            self.assertEqual(orig.count_primes(n), opt.count_primes(n), n)

    def test_fib(self):
        for n in range(0, 22):
            self.assertEqual(orig.fib(n), opt.fib(n))
        self.assertEqual(opt.fib(50), 12586269025)

    def test_matrix(self):
        rnd = random.Random(3)
        A = [[rnd.randint(-5, 5) for _ in range(12)] for _ in range(9)]
        B = [[rnd.randint(-5, 5) for _ in range(7)] for _ in range(12)]
        self.assertEqual(orig.matrix_multiply(A, B), opt.matrix_multiply(A, B))

    def test_pipeline(self):
        rnd = random.Random(4)
        M = [[rnd.randint(0, 9) for _ in range(20)] for _ in range(20)]
        a = orig.run_pipeline(self.records, self.ids, 2000, 18, M)
        b = opt.run_pipeline(self.records, self.ids, 2000, 18, M)
        self.assertEqual(a, b)


if __name__ == "__main__":
    unittest.main(verbosity=2)
