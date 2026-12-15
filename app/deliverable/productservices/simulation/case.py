"""Sprint 1 fixed two-bus AC power flow."""

import json
import math

import pandapower as pp
from pandapower.auxiliary import LoadflowNotConverged

CASE_ID = "two-bus-20kv-v1"


def build_network():
    net = pp.create_empty_network(name=CASE_ID, f_hz=50, sn_mva=1)
    slack = pp.create_bus(net, vn_kv=20, name="BUS-SLACK")
    load = pp.create_bus(net, vn_kv=20, name="BUS-LOAD")
    pp.create_ext_grid(net, slack, vm_pu=1.0, va_degree=0)
    pp.create_line_from_parameters(
        net, slack, load, name="LINE-1", length_km=1, r_ohm_per_km=0.2,
        x_ohm_per_km=0.4, c_nf_per_km=0, g_us_per_km=0, max_i_ka=0.1,
    )
    pp.create_load(net, load, p_mw=1.0, q_mvar=0.3)
    return net


def finite_value(value):
    result = float(value)
    if not math.isfinite(result):
        raise ValueError("Power-flow calculation returned a non-finite value")
    return result


def solve_case():
    net = build_network()
    pp.runpp(net, algorithm="nr", init="flat", tolerance_mva=1e-10, numba=False)
    if not net.converged:
        raise LoadflowNotConverged("Fixed case did not converge")

    return {
        "caseId": CASE_ID,
        "converged": True,
        "buses": [
            {"id": name, "voltagePu": finite_value(net.res_bus.at[index, "vm_pu"])}
            for index, name in net.bus["name"].items()
        ],
        "lines": [
            {"id": name, "loadingPercent": finite_value(net.res_line.at[index, "loading_percent"])}
            for index, name in net.line["name"].items()
        ],
    }


if __name__ == "__main__":
    print(json.dumps(solve_case(), allow_nan=False, indent=2))
