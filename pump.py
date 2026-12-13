"""Estimate the intersection of quadratic pump and system curves."""
import argparse
from math import sqrt, isfinite


def operating_point(shutoff, static, pump_k, pipe_k, efficiency):
    """Return flow (m³/h), head (m), hydraulic and shaft power (kW)."""
    if not all(map(isfinite, (shutoff, static, pump_k, pipe_k, efficiency))):
        raise ValueError("All inputs must be finite")
    if not (shutoff > static >= 0 and pump_k > 0 and pipe_k >= 0 and 0 < efficiency <= 100):
        raise ValueError("Require shutoff > static >= 0, pump_k > 0, pipe_k >= 0 and efficiency in (0,100]")
    flow = sqrt((shutoff - static) / (pump_k + pipe_k))
    head = static + pipe_k * flow**2
    hydraulic = 9.81 * flow / 3600 * head
    return flow, head, hydraulic, hydraulic * 100 / efficiency


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for key, default in dict(shutoff=50, static=10, pump_k=.006, pipe_k=.010, efficiency=75).items():
        parser.add_argument("--" + key, type=float, default=default)
    try:
        values = operating_point(**vars(parser.parse_args()))
    except ValueError as error:
        parser.error(str(error))
    print("Flow %.2f m³/h | Head %.2f m | Water %.2f kW | Shaft %.2f kW" % values)
