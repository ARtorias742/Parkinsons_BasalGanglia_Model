import numpy as np
import matplotlib.pyplot as plt
import pickle

def analyze_results():
    with open('data/output/sweep_results.pkl', 'rb') as f:
        results = pickle.load(f)
    
    for key, data in results.items():
        plt.figure(figsize=(10, 6))
        plt.plot(data['t'], data['v_gpi'], label='GPi')
        plt.plot(data['t'], data['v_stn'], label='STN', alpha=0.7)
        plt.plot(data['t'], data['v_gpe'], label='GPe', alpha=0.7)
        plt.title(f'Voltage Traces ({key})')
        plt.xlabel('Time (ms)')
        plt.ylabel('Membrane Potential (mV)')
        plt.legend()
        plt.savefig(f'results/figures/{key}.png')
        plt.close()
    
    # Example metric: GPi firing rate
    firing_rates = {}
    for key, data in results.items():
        v_gpi = data['v_gpi']
        spikes = np.sum((v_gpi[:-1] < 0) & (v_gpi[1:] >= 0))  # Count threshold crossings
        firing_rates[key] = spikes / (len(v_gpi) * 0.025 / 1000)  # Hz
    
    return firing_rates