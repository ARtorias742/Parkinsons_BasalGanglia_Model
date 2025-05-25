from neuron import h

class DBS:
    def __init__(self, target, frequency, amplitude, pulse_width):
        self.stim = h.IClamp(target(0.5))
        self.stim.delay = 0
        self.stim.dur = 1e9  # Long duration
        self.stim.amp = 0
        self.pulse = h.NetStim()
        self.pulse.start = 0
        self.pulse.number = 1e9
        self.pulse.interval = 1000 / frequency  # ms
        self.nc = h.NetCon(self.pulse, self.stim)
        self.nc.weight[0] = amplitude
        self.nc.delay = pulse_width