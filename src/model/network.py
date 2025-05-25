from .neurons import STN, GPe, GPi
from .synapses import Synapse, InhibitorySynapse

class BasalGangliaNetwork:
    def __init__(self, dopamine_level=1.0):
        # Initialize neurons
        self.stn = STN()
        self.gpe = GPe()
        self.gpi = GPi()
        
        # Connect neurons (simplified direct/indirect pathways)
        self.stn_to_gpe = Synapse(self.stn.cell(0.5), self.gpe.cell(0.5), 0.1, 1, dopamine_level)
        self.gpe_to_stn = InhibitorySynapse(self.gpe.cell(0.5), self.stn.cell(0.5), 0.2, 1, dopamine_level)
        self.gpe_to_gpi = InhibitorySynapse(self.gpe.cell(0.5), self.gpi.cell(0.5), 0.2, 1, dopamine_level)
        self.stn_to_gpi = Synapse(self.stn.cell(0.5), self.gpi.cell(0.5), 0.15, 1, dopamine_level)
        
        # Recording vectors
        self.v_stn = h.Vector().record(self.stn.cell(0.5)._ref_v)
        self.v_gpe = h.Vector().record(self.gpe.cell(0.5)._ref_v)
        self.v_gpi = h.Vector().record(self.gpi.cell(0.5)._ref_v)
        self.t = h.Vector().record(h._ref_t)