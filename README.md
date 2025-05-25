# Parkinson's Basal Ganglia Model

Simulates basal ganglia dysfunction in Parkinson's disease using NEURON.

## Setup
1. Install NEURON: `pip install neuron`
2. Install dependencies: `pip install -r requirements.txt`
3. Run simulations: `python scripts/parameter_sweep.py`
4. Analyze results: `python scripts/analysis.py`

## Structure
- `src/model/`: Neuron, synapse, network, and DBS implementations
- `scripts/`: Simulation and analysis scripts
- `data/output/`: Simulation results
- `results/figures/`: Output plots