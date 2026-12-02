import numpy as np

class Bob:
    def __init__(self, num_bits, dark_count_rate=0.0):
        self.bases = np.random.randint(2, size=num_bits)
        self.bits = []
        self.dark_count_rate = dark_count_rate

    def recive_and_measure(self, qubits):
        for q, base in zip(qubits, self.bases):
            if np.random.rand() < self.dark_count_rate:
                self.bits.append(np.random.choice([0, 1]))
                q.measure(base) 
            else:
                self.bits.append(q.measure(base))