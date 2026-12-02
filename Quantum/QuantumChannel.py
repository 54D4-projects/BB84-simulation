import numpy as np

class QuantumChannel:
    @staticmethod
    def transmit(qubits, noise_rate):
        for q in qubits:
            if np.random.rand() < noise_rate:
                random_bit = np.random.choice([0, 1])
                random_basis = np.random.choice([0, 1])
                q.__init__(random_bit, random_basis) 
        return qubits