import math
import unittest

from app.deliverable.productservices.simulation.case import solve_case
from app.deliverable.productservices.simulation.reference import (
    LOADING_TOLERANCE_PP,
    VOLTAGE_TOLERANCE_PU,
    reference_values,
)


class FixedCaseTests(unittest.TestCase):
    def test_fixed_case_matches_independent_analytic_reference(self):
        result = solve_case()
        expected = reference_values()

        self.assertEqual(result["caseId"], "two-bus-20kv-v1")
        self.assertIs(result["converged"], expected["converged"])
        self.assertEqual(len(result["buses"]), len(expected["buses"]))
        self.assertEqual(len(result["lines"]), len(expected["lines"]))
        observed_buses = {bus["id"]: bus["voltagePu"] for bus in result["buses"]}
        observed_lines = {line["id"]: line["loadingPercent"] for line in result["lines"]}
        self.assertEqual(observed_buses.keys(), expected["buses"].keys())
        self.assertEqual(observed_lines.keys(), expected["lines"].keys())
        for bus_id, voltage in observed_buses.items():
            self.assertTrue(math.isfinite(voltage))
            self.assertAlmostEqual(voltage, expected["buses"][bus_id], delta=VOLTAGE_TOLERANCE_PU)
        for line_id, loading in observed_lines.items():
            self.assertTrue(math.isfinite(loading))
            self.assertAlmostEqual(loading, expected["lines"][line_id], delta=LOADING_TOLERANCE_PP)

    def test_two_runs_return_the_same_values(self):
        self.assertEqual(solve_case(), solve_case())
