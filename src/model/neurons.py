from neuron import h
import numpy as np

class STN:
    def __init__(self):
        self.cell = h.Section(name='stn')
        self.cell.diam = 20  # um
        self.cell.L = 20     # um
        self.cell.insert('hh')  # Hodgkin-Huxley dynamics
        self.cell.gnabar_hh = 0.12  # Sodium conductance
        self.cell.gkbar_hh = 0.036  # Potassium conductance
        self.cell.gl_hh = 0.0003    # Leak conductance
        self.cell.el_hh = -60       # Leak reversal potential

class GPe:
    def __init__(self):
        self.cell = h.Section(name='gpe')
        self.cell.diam = 25
        self.cell.L = 25
        self.cell.insert('hh')
        self.cell.gnabar_hh = 0.1
        self.cell.gkbar_hh = 0.03
        self.cell.gl_hh = 0.0003
        self.cell.el_hh = -65

class GPi:
    def __init__(self):
        self.cell = h.Section(name='gpi')
        self.cell.diam = 30
        self.cell.L = 30
        self.cell.insert('hh')
        self.cell.gnabar_hh = 0.1
        self.cell.gkbar_hh = 0.03
        self.cell.gl_hh = 0.0003
        self.cell.el_hh = -65
s