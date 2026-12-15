"""Independent analytic reference for the fixed two-bus network."""

import json
import platform
from decimal import Decimal, localcontext

VOLTAGE_TOLERANCE_PU = 1e-8
LOADING_TOLERANCE_PP = 1e-5


def reference_values():
    # Express the circuit on the documented 20 kV / 1 MVA base.
    with localcontext() as context:
        context.prec = 40
        voltage_base_kv = Decimal("20")
        apparent_power_base_mva = Decimal("1")
        impedance_base_ohm = voltage_base_kv**2 / apparent_power_base_mva
        r = Decimal("0.2") / impedance_base_ohm
        x = Decimal("0.4") / impedance_base_ohm
        p = Decimal("1") / apparent_power_base_mva
        q = Decimal("0.3") / apparent_power_base_mva
        sending_voltage_pu = Decimal("1")

        # Solve the voltage-squared quadratic and take its high-voltage root.
        coefficient = sending_voltage_pu**2 - 2 * (r * p + x * q)
        constant = (r**2 + x**2) * (p**2 + q**2)
        receiving_voltage_squared = (coefficient + (coefficient**2 - 4 * constant).sqrt()) / 2
        receiving_voltage_pu = receiving_voltage_squared.sqrt()

        current_base_ka = apparent_power_base_mva / (Decimal(3).sqrt() * voltage_base_kv)
        line_current_ka = (p**2 + q**2).sqrt() / receiving_voltage_pu * current_base_ka
        loading_percent = line_current_ka / Decimal("0.1") * 100

        return {
            "converged": True,
            "buses": {"BUS-SLACK": float(sending_voltage_pu), "BUS-LOAD": float(receiving_voltage_pu)},
            "lines": {"LINE-1": float(loading_percent)},
        }


if __name__ == "__main__":
    print(json.dumps({
        "caseId": "two-bus-20kv-v1",
        "python": platform.python_version(),
        "reference": reference_values(),
        "absoluteTolerances": {
            "voltagePu": VOLTAGE_TOLERANCE_PU,
            "loadingPercentagePoints": LOADING_TOLERANCE_PP,
        },
    }, indent=2))
