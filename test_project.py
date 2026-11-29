
import unittest
import math

from src.algorithm import calculate_rf_parameters, analyze_network


class TestRFNetworkAnalyzer(unittest.TestCase):

    def test_return_loss(self):
        result = calculate_rf_parameters(-20, -3)
        self.assertAlmostEqual(result["return_loss"], 20)

    def test_vswr(self):
        result = calculate_rf_parameters(-20, -3)
        self.assertAlmostEqual(result["vswr"], 1.2222, places=3)

    def test_insertion_loss(self):
        result = calculate_rf_parameters(-15, -5)
        self.assertEqual(result["insertion_loss"], 5)

    def test_transmission_gain(self):
        result = calculate_rf_parameters(-10, -2)
        self.assertEqual(result["transmission_gain"], -2)

    def test_invalid_s11(self):
        with self.assertRaises(ValueError):
            calculate_rf_parameters(2, -3)

    def test_network_analysis(self):
        measurements = [
            (1000, -20, -3),
            (2000, -15, -5)
        ]

        results = analyze_network(measurements)

        self.assertEqual(len(results), 2)
        self.assertEqual(results[0]["frequency"], 1000)

    def test_perfect_reflection(self):
        result = calculate_rf_parameters(0, -3)
        self.assertTrue(math.isinf(result["vswr"]))


if __name__ == "__main__":
    unittest.main()
