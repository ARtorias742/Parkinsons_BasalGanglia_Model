from neuron import h

class Synapse:
    def __init__(self, source, target, weight, delay, dopamine_level=1.0):
        self.syn = h.ExpSyn(target)
        self.syn.tau = 5  # ms
        self.syn.e = 0    # Reversal potential (excitatory)
        self.weight = weight * dopamine_level  # Dopamine modulates strength
        self.nc = h.NetCon(source, self.syn)
        self.nc.weight[0] = self.weight
        self.nc.delay = delay  # ms

class InhibitorySynapse:
    def __init__(self, source, target, weight, delay, dopamine_level=1.0):
        self.syn = h.ExpSyn(target)
        self.syn.tau = 10  # ms
        self.syn.e = -80   # Reversal potential (inhibitory)
        self.weight = weight / max(dopamine_level, 0.1)  # Inverse dopamine effect
        self.nc = h.NetCon(source, self.syn)
        self.nc.weight[0] = self.weight
        self.nc.delay = delay