import numpy as np

class Eve:
    def __init__(self, num_bits):
        self.bases = np.random.randint(2, size=num_bits)
        self.bits = []

    def intercept(self, qubits):
        self.bits = [q.measure(base) for q, base in zip(qubits, self.bases)]
        return qubits