# Research Operations

A Python-based collection of Operations Research and mathematical optimization models, focused on applying linear programming, network flow, and graph algorithms to resource allocation, production scheduling, and routing problems.

## Overview

This repository documents my work in Operations Research through Python implementations of mathematical optimization and graph routing models. Each script formulates a real-world or structured decision problem, enforces its constraints, and computes optimal solutions or shortest paths.

## Topics Covered

- **Linear Programming:** Formulating objective functions, capacity limits, yield/blending ratios, and multi-period constraints
- **Production & Inventory Optimization:** Modeling multi-model production mixes, sequential processing yields, and monthly inventory carryover
- **Network Flow & Transshipment:** Balancing supply, demand, and flow conservation across directed distribution networks
- **Shortest-Path Algorithms:** Computing minimum-distance routes using Dijkstra's algorithm and Floyd's all-pairs algorithm

## Technologies

- Python 3
- NumPy
- SciPy

## Repository Structure

| File | Model / Problem Summary |
| --- | --- |
| `investment_cashflow_lp.py` | Multi-period investment allocation over 5 years across four projects and a 6.5% annual bank reinvestment option |
| `production_mix_ratio_lp.py` | Multi-model production mix LP with raw material limits, labor capacity, minimum demand, and 3:2:5 output ratios |
| `production_inventory_scheduling_lp.py` | Multi-period production and inventory carryover schedule across June–August under monthly hour capacities and holding costs |
| `juice_blending_mix_lp.py` | Canned juice blending and production mix LP balancing fruit supply, conversion yields, and juice blend ratios |
| `sugar_processing_yield_lp.py` | Multi-stage sugarcane syrup conversion LP modeling brown, white, and powdered sugar plus molasses yields and weekly minimums |
| `oil_pipeline_transshipment.py` | Minimum-cost transshipment network flow model across pumping and receiving stations with distance-proportional pipeline costs |
| `dijkstra_city_shortest_path.py` | Shortest-path routing via Dijkstra's algorithm across an 8-city directed distance network for multiple city pairs |
| `floyd_all_pairs_shortest_path.py` | All-pairs shortest paths via Floyd's algorithm on a 7-node distance network with unidirectional arcs `(7, 6)` and `(6, 4)` |

Each script includes a top-level docstring summarizing its formulation, constraints, and solution approach.

## Getting Started

### Prerequisites

- Python 3
- NumPy
- SciPy

### Setup

Clone the repository:

```bash
git clone https://github.com/Szagloul/Research_Operations.git
cd Research_Operations
```

Install the required libraries:

```bash
python3 -m pip install numpy scipy
```

Run an individual script:

```bash
python3 production_mix_ratio_lp.py
```

Replace `production_mix_ratio_lp.py` with the script you want to run.

## Purpose

This project demonstrates my interest in applied mathematics, mathematical modeling, and computational optimization. It reflects my work at the intersection of computer science and mathematics, using Python to model structured decision problems and compute optimal solutions.

## Author

**Saif Zagloul**

GitHub: [@Szagloul](https://github.com/Szagloul)
