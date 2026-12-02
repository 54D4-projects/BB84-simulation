import numpy as np

ket_0 = np.array([1, 0])
ket_1 = np.array([0, 1])
ket_plus = np.array([1/np.sqrt(2), 1/np.sqrt(2)])
ket_minus = np.array([1/np.sqrt(2), -1/np.sqrt(2)])

class Qubit:
    def __init__(self, bit, basis):
        if basis == 0:
            self.state = ket_0 if bit == 0 else ket_1
        else:   
            self.state = ket_plus if bit == 0 else ket_minus

    def measure(self, measurment_basis):
        if measurment_basis == 0:
            prob_0 = np.round(np.abs(np.dot(ket_0, self.state))**2, 5)
            result = np.random.choice([0, 1], p=[prob_0, 1-prob_0])
            self.state = ket_0 if result == 0 else ket_1
            return result
        else:
            prob_plus = np.round(np.abs(np.dot(ket_plus, self.state))**2, 5)
            result = np.random.choice([0, 1], p=[prob_plus, 1-prob_plus])
            self.state = ket_plus if result == 0 else ket_minus
            return result