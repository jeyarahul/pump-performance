from pump import operating_point
from math import isclose

q, h, water, shaft = operating_point(50, 10, .006, .010, 75)
assert q == 50 and h == 35
assert isclose(shaft, 6.358333333333333)
assert operating_point(50, 20, .006, .010, 75)[0] < q
try:
    operating_point(50, 55, .006, .010, 75)
except ValueError:
    pass
else:
    raise AssertionError("Excess static head accepted")