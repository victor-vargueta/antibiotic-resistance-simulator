# Antibiotic Resistance Evolution Simulator

Simulate how a single resistant bacterium overtakes a population under antibiotic pressure, using basic natural selection mechanics.

![Resistant % over 30 generations](resistance_curve.png)

## Why this matters

Antibiotic resistance is one of the most visible examples of real-time evolution happening today. The key insight is about selection pressure: antibiotics don't *create* resistance — they *reveal* it, by killing off susceptible bacteria and leaving resistant ones to reproduce and take over the population.

This simulator makes that invisible process visible. It's personal for me because I saw the downstream side of this daily as a Certified Medical Assistant, QA'ing culture results — without ever really seeing *why* we rotated antibiotics the way we did. Watching a population flip from 99% susceptible to 99% resistant in a handful of generations makes that "why" concrete. This isn't speculative future science — it's already happening in ICUs.

## How it works

Each generation runs through three stages:

1. **Selection** — antibiotic exposure kills off a large share of susceptible bacteria (85% die) while resistant bacteria mostly survive (only 5% die).
2. **Repopulation** — survivors reproduce back up to the original population size of 1,000, preserving whatever resistant/susceptible ratio survival left behind.
3. **Tracking** — the resistant percentage for that generation is recorded, generation by generation, for plotting.

The simulation starts with 1 resistant bacterium out of 1,000 (0.1%) and runs for 30 generations by default.

## Model parameters

| Parameter | Value |
|---|---|
| Population size | 1,000 |
| Starting resistant count | 1 |
| Susceptible death rate | 85% |
| Resistant death rate | 5% |
| Generations simulated | 30 |

## Running it

```bash
pip install -r requirements.txt
python antibiotic_resistance_sim.py
```

This runs the full 30-generation simulation and displays a line chart of resistant percentage over time.

## Skills used

- Python (OOP — a `Bacterium` class models each individual)
- Probability (weighted random survival based on selection pressure)
- `matplotlib` (data visualization)
- Natural selection / population genetics logic

## Limitations & future work

- Resistance is modeled as binary (`resistant` / `susceptible`), not as a spectrum — real-world resistance mechanisms vary in degree.
- No mutation is modeled: resistance is fixed from generation 0, rather than arising spontaneously during the simulation.
- Repopulation is deterministic (proportional scale-up), not stochastic — real reproduction has more randomness/variance generation-to-generation.
- Possible extensions: variable antibiotic concentration, mutation rate, multiple antibiotic classes with rotation (tying back to the QA rotation logic that inspired this project).
