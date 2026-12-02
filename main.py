import numpy as np
import random
from Hosts.Alice import Alice
from Quantum.QuantumChannel import QuantumChannel
from Hosts.Bob import Bob
from Hosts.Eve import Eve
from error_corection.error_correction import error_correction_cascade


def run_realistic_bb84(num_qubits=200, eve_present=False, channel_noise=0.05, dark_counts=0.02):
    print(f"--- Simulation Start (Qubits: {num_qubits}, Eavesdropping: {eve_present}) ---")
    
    alice = Alice(num_qubits)
    qubits = alice.generate_qubits()

    qubits = QuantumChannel.transmit(qubits, noise_rate=channel_noise)

    if eve_present:
        eve = Eve(num_qubits)
        qubits = eve.intercept(qubits)

    bob = Bob(num_qubits, dark_count_rate=dark_counts)
    bob.recive_and_measure(qubits)

    sifted_key_alice = []
    sifted_key_bob = []

    for i in range(num_qubits):
        if alice.bases[i] == bob.bases[i]:
            sifted_key_alice.append(alice.bits[i])
            sifted_key_bob.append(bob.bits[i])

    sample_size = len(sifted_key_alice) // 2
    alice_sample = sifted_key_alice[:sample_size]
    bob_sample = sifted_key_bob[:sample_size]

    errors = sum(1 for a, b in zip(alice_sample, bob_sample) if a != b)
    error_rate = errors / sample_size if sample_size > 0 else 0

    print(f"Sifted key length: {len(sifted_key_alice)} bits")
    print(f"Errors in test sample: {errors}/{sample_size} (QBER: {error_rate*100:.2f}%)")

    error_threshold = 0.11

    if error_rate > error_threshold:
        print("ALARM: QBER exceeded the 11% threshold! Key discarded.\n")
        return None, None
    else:
        final_key_alice = sifted_key_alice[sample_size:]
        final_key_bob = sifted_key_bob[sample_size:]
        print("SUCCESS: QBER is acceptable. Passing key to error correction...\n")
        return final_key_alice, final_key_bob


a_key, b_key = run_realistic_bb84(num_qubits=800, eve_present=False, channel_noise=0.04, dark_counts=0.01)

if a_key and b_key:
    initial_errors = sum(1 for a, b in zip(a_key, b_key) if a != b)
    print(f"Number of physical errors to fix via Cascade: {initial_errors} (out of {len(a_key)} bits)")

    bob_corrected_key, corrections = error_correction_cascade(a_key, b_key)

    final_errors = sum(1 for a, b in zip(a_key, bob_corrected_key) if a != b)
    print("\n--- FINAL VERIFICATION ---")
    if final_errors == 0:
        print("FULL SUCCESS: The final key for Alice and Bob is 100% identical and secure!")
    else:
        print(f"WARNING: {final_errors} errors remaining (try increasing the number of Cascade iterations).")