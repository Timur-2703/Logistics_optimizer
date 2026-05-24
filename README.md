# Logistics Optimizer

## Problem Description
We optimize delivery routes between warehouses and stores 
using Linear Programming to minimize total delivery costs.

## Data

### Warehouses
- Warehouse A: 100 units
- Warehouse B: 150 units
- Warehouse C: 80 units

### Stores
- Store 1: 60 units
- Store 2: 80 units
- Store 3: 50 units
- Store 4: 70 units
- Store 5: 40 units

### Trucks
- Truck 1: 80 units
- Truck 2: 60 units
- Truck 3: 100 units
- Truck 4: 70 units

## Results
Minimum delivery cost: 450$

Optimal delivery plan:
- Warehouse A → Store 1: 50 units
- Warehouse A → Store 3: 50 units
- Warehouse B → Store 1: 10 units
- Warehouse B → Store 4: 70 units
- Warehouse B → Store 5: 40 units
- Warehouse C → Store 2: 80 units

## How to Run
1. Install dependencies:
pip install pulp

2. Run:
python main.py

## Technologies
- Python 3
- PuLP