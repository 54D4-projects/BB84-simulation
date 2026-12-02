import random

def get_parity(bit_list):
    return sum(bit_list) % 2

def bisect_error(alice_bits, bob_bits, original_indices):
    if len(alice_bits) == 1:
        return original_indices[0]

    mid = len(alice_bits) // 2
    alice_left_parity = get_parity(alice_bits[:mid])
    bob_left_parity = get_parity(bob_bits[:mid])

    if alice_left_parity != bob_left_parity:
        return bisect_error(alice_bits[:mid], bob_bits[:mid], original_indices[:mid])
    else:
        return bisect_error(alice_bits[mid:], bob_bits[mid:], original_indices[mid:])

def cascade_pass(alice_key, bob_key, block_size, seed):
    indices = list(range(len(alice_key)))
    random.seed(seed)
    random.shuffle(indices)

    shuffled_alice = [alice_key[i] for i in indices]
    shuffled_bob = [bob_key[i] for i in indices]

    corrections = 0

    for i in range(0, len(shuffled_alice), block_size):
        end = i + block_size
        a_block = shuffled_alice[i:end]
        b_block = shuffled_bob[i:end]

        block_indices = indices[i:end]
        if get_parity(a_block) != get_parity(b_block):
            error_idx = bisect_error(a_block, b_block, block_indices)
            bob_key[error_idx] = 1 - bob_key[error_idx]
            corrections += 1
    return corrections

def error_correction_cascade(alice_key, bob_key, passes=4, initial_block_size=8):
    bob_key_copy = list(bob_key)
    total_corrections = 0
    block_size = initial_block_size

    print("Starting error correction...")

    for p in range(passes):
        seed = 1000 + p
        corr = cascade_pass(alice_key, bob_key_copy, block_size, seed)
        total_corrections += corr
        print(f"Pass {p+1}: found and fixed {corr} errors. (Block size: {block_size})")
        block_size *= 2

        if alice_key == bob_key_copy:
            print(f"Keys are 100% identical after {p+1} passes!")
            break

    return bob_key_copy, total_corrections