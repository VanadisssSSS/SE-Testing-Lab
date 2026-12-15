import unittest
from unittest.mock import patch

from pandapower.auxiliary import LoadflowNotConverged

from app.deliverable.productservices.simulation import case, service
from app.deliverable.productservices.simulation.reference import (
    LOADING_TOLERANCE_PP,
    VOLTAGE_TOLERANCE_PU,
    reference_values,
)


class SimulationServiceTests(unittest.TestCase):
    def setUp(self):
        self.client = service.app.test_client()
        self.valid_request = {"caseId": "two-bus-20kv-v1"}

    def post_case(self):
        return self.client.post("/simulate", json=self.valid_request)

    def assert_error(self, response, status, code):
        self.assertEqual(response.status_code, status)
        body = response.get_json()
        self.assertEqual(set(body), {"error"})
        self.assertEqual(body["error"]["code"], code)
        self.assertTrue(body["error"]["message"])

    def test_health(self):
        response = self.client.get("/health")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json(), {"status": "ok"})

    def test_success_returns_real_calculation(self):
        response = self.post_case()
        self.assertEqual(response.status_code, 200)
        result = response.get_json()
        expected = reference_values()
        self.assertEqual(result["caseId"], self.valid_request["caseId"])
        self.assertIs(result["converged"], True)
        self.assertEqual([bus["id"] for bus in result["buses"]], ["BUS-SLACK", "BUS-LOAD"])
        self.assertEqual([line["id"] for line in result["lines"]], ["LINE-1"])
        for bus in result["buses"]:
            self.assertAlmostEqual(
                bus["voltagePu"], expected["buses"][bus["id"]], delta=VOLTAGE_TOLERANCE_PU,
            )
        line = result["lines"][0]
        self.assertAlmostEqual(
            line["loadingPercent"], expected["lines"][line["id"]], delta=LOADING_TOLERANCE_PP,
        )

    def test_rejects_unknown_case(self):
        response = self.client.post("/simulate", json={"caseId": "missing"})
        self.assert_error(response, 404, "UNKNOWN_CASE")

    def test_rejects_invalid_fields_and_types(self):
        invalid_inputs = (
            {}, [], {"caseId": 1}, {"caseId": None}, {"caseId": True}, {"caseId": " "},
            {"caseId": "two-bus-20kv-v1", "loadMultiplier": 2},
        )
        with patch.object(service, "solve_case") as solve_case:
            for body in invalid_inputs:
                with self.subTest(body=body):
                    response = self.client.post("/simulate", json=body)
                    self.assert_error(response, 400, "INVALID_INPUT")
            solve_case.assert_not_called()

    def test_rejects_malformed_json(self):
        response = self.client.post("/simulate", data="{", content_type="application/json")
        self.assert_error(response, 400, "INVALID_INPUT")

    def test_rejects_unsupported_media_type(self):
        response = self.client.post("/simulate", data="{}", content_type="text/plain")
        self.assert_error(response, 415, "UNSUPPORTED_MEDIA_TYPE")

    def test_rejects_oversized_body(self):
        response = self.client.post("/simulate", json={"caseId": "x" * 4096})
        self.assert_error(response, 413, "PAYLOAD_TOO_LARGE")

    def test_distinguishes_non_convergence(self):
        with patch.object(case.pp, "runpp", side_effect=LoadflowNotConverged("solver detail")):
            response = self.post_case()
        self.assert_error(response, 422, "NOT_CONVERGED")
        self.assertNotIn("solver detail", response.get_data(as_text=True))

    def test_sanitizes_internal_failure(self):
        with patch.object(service, "solve_case", side_effect=RuntimeError("internal detail")):
            with self.assertLogs(service.app.logger, level="ERROR"):
                response = self.post_case()
        self.assert_error(response, 500, "INTERNAL_ERROR")
        self.assertNotIn("internal detail", response.get_data(as_text=True))

    def test_rejects_non_finite_solver_output(self):
        runpp = case.pp.runpp

        def runpp_with_nan(net, **options):
            runpp(net, **options)
            net.res_bus.at[0, "vm_pu"] = float("nan")

        with patch.object(case.pp, "runpp", side_effect=runpp_with_nan):
            with self.assertLogs(service.app.logger, level="ERROR"):
                response = self.post_case()
        self.assert_error(response, 500, "INTERNAL_ERROR")
