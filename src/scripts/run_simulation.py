from neuron import h
from src.model.network import BasalGangliaNetwork
from src.model.dbs import DBS
import numpy as np

h.load_file('stdrun.hoc')

def run_simulation(dopamine_level=1.0, dbs_freq=0, dbs_amp=0, dbs_pw=0.1, duration=1000):
    # Initialize network
    bg = BasalGangliaNetwork(dopamine_level)
    
    # Apply DBS if frequency > 0
    if dbs_freq > 0:
        dbs = DBS(bg.stn.cell, dbs_freq, dbs_amp, dbs_pw)
    
    # Set up simulation
    h.tstop = duration
    h.dt = 0.025
    
    # Input stimulus (e.g., cortical input to STN)
    stim = h.IClamp(bg.stn.cell(0.5))
    stim.delay = 100
    stim.dur = 800
    stim.amp = 0.1
    
    # Run simulation
    h.run()
    
    # Save results
    results = {
        't': np.array(bg.t),
        'v_stn': np.array(bg.v_stn),
        'v_gpe': np.array(bg.v_gpe),
        'v_gpi': np.array(bg.v_gpi)
    }
    
    return results