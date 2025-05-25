import numpy as np
from run_simulation import run_simulation
import pickle

def parameter_sweep():
    dopamine_levels = np.linspace(0.1, 1.0, 5)  # Simulate dopamine depletion
    dbs_frequencies = [0, 130, 200]  # Hz (0 = no DBS)
    results = {}
    
    for dop in dopamine_levels:
        for freq in dbs_frequencies:
            key = f'dop_{dop:.2f}_freq_{freq}'
            print(f'Running: {key}')
            result = run_simulation(
                dopamine_level=dop,
                dbs_freq=freq,
                dbs_amp=0.2 if freq > 0 else 0,
                dbs_pw=0.1,
                duration=1000
            )
            results[key] = result
    
    # Save results
    with open('data/output/sweep_results.pkl', 'wb') as f:
        pickle.dump(results, f)
    
    return results