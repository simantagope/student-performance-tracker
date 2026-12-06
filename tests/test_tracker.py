"""Unit tests for Student Performance Tracker calculations."""

import unittest
from src.tracker import calculate_performance


class StudentPerformanceTests(unittest.TestCase):
    def test_calculates_total_average_and_grade(self):
        report = calculate_performance("Alex", [90, 80, 70])
        self.assertEqual(report["total"], 240.0)
        self.assertEqual(report["average"], 80.0)
        self.assertEqual(report["grade"], "A")

    def test_marks_below_pass_threshold_need_improvement(self):
        report = calculate_performance("Sam", [90, 30, 80])
        self.assertEqual(report["result"], "Needs Improvement")

    def test_rejects_marks_above_100(self):
        with self.assertRaises(ValueError):
            calculate_performance("Alex", [75, 105])

    def test_rejects_empty_name(self):
        with self.assertRaises(ValueError):
            calculate_performance(" ", [70, 80])

    def test_rejects_empty_marks(self):
        with self.assertRaises(ValueError):
            calculate_performance("Alex", [])


if __name__ == "__main__":
    unittest.main()
