import numpy as np
from Quantum.Qubit import Qubit


class Alice:
    def __init__(self, num_bits):
        self.num_bits = num_bits
        self.bits = np.random.randint(2, size=num_bits)
        self.bases = np.random.randint(2, size=num_bits)

    def generate_qubits(self):
        return [Qubit(b, base) for b, base in zip(self.bits, self.bases)]