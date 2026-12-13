# Centrifugal pump operating point

Inspired by my mechanical maintenance internship at IREL. The examples use illustrative values, independent of plant records.

```sh
python pump.py
python pump.py --static 20 --efficiency 70
```

Python 3, no dependencies. The default pump curve H = 50 − 0.006Q² intersects the system curve H = 10 + 0.010Q² at **50 m³/h and 35 m**. Raising static head reduces flow.

| Input | Unit |
|---|---|
| shutoff, static | m |
| pump_k, pipe_k | m per (m³/h)² |
| efficiency | % |

Shaft power = ρgQH / η using water at 1000 kg/m³, flow converted to m³/s and efficiency as a fraction. The default result is 6.36 kW. Assumes steady flow and fixed efficiency. Actual pump selection requires measured curves and fluid properties.

[Interactive workbench](https://jeyarahul.github.io/mechlab/)