import numpy as np
from math import erfc, sqrt

from config import (
    SNR_VALUES,
    NUM_BITS_BER,
    CHUNK_BITS,
    CHIP_RATE,
    BIT_RATE,
    FREQUENCY_0,
    FREQUENCY_1
)

from encoder import manchester_encode, manchester_decode
from channel import add_awgn

def run_ber_experiment(modulation_schemes):
    """
    Measure BER for each modulation scheme across different SNR values.

    modulation_schemes must map each scheme name to a pair:
    (modulator_function, demodulator_function).
    """

    rng = np.random.default_rng(12345)

    # Generate the same information bits for every modulation scheme
    random_bits = rng.integers(
        0, 2,
        size=NUM_BITS_BER,
        dtype=np.uint8
    )

    ber_results = {}

    for scheme_index, (name, functions) in enumerate(modulation_schemes.items()):

        modulator, demodulator = functions
        ber_values = []

        for snr_index, snr_db in enumerate(SNR_VALUES):

            total_errors = 0
            total_bits = 0

            # Process bits in smaller chunks to reduce memory usage
            noise_rng = np.random.default_rng(1000 + snr_index)

            for start in range(0, NUM_BITS_BER, CHUNK_BITS):

                end = min(start + CHUNK_BITS, NUM_BITS_BER)
                bits_chunk = random_bits[start:end]

                # Transmitter
                chips = manchester_encode(bits_chunk)
                transmitted = modulator(chips)

                # Channel
                received = add_awgn(transmitted, snr_db, noise_rng)

                # Receiver
                soft_chips = demodulator(received)
                recovered_bits = manchester_decode(soft_chips)

                # Count errors
                total_errors += np.sum(bits_chunk != recovered_bits)
                total_bits += len(bits_chunk)

            ber = total_errors / total_bits
            ber_values.append(ber)

        ber_results[name] = np.array(ber_values)

    return ber_results

def calculate_theoretical_ber():
    """Calculate theoretical BER curves for the three modulation schemes."""

    snr_linear = 10 ** (SNR_VALUES / 10)

    def q_function(x):
        return np.array([
            0.5 * erfc(float(value) / sqrt(2))
            for value in x
        ])

    theoretical_results = {
        "BASK": q_function(np.sqrt(50 * snr_linear)),
        "BFSK": q_function(np.sqrt(50 * snr_linear)),
        "BPSK": q_function(np.sqrt(100 * snr_linear))
    }

    return theoretical_results

def calculate_spectral_efficiency():
    """Estimate bandwidth and spectral efficiency for each modulation."""

    bandwidths = {
        "BASK": 2 * CHIP_RATE,
        "BPSK": 2 * CHIP_RATE,
        "BFSK": abs(FREQUENCY_1 - FREQUENCY_0) + 2 * CHIP_RATE
    }

    efficiencies = {
        name: BIT_RATE / bandwidth
        for name, bandwidth in bandwidths.items()
    }

    print("\n========== SPECTRAL EFFICIENCY ==========")
    print(f"Information bit rate: {BIT_RATE:.0f} bits/s")
    print()
    print(f"{'Modulation':<12} {'Bandwidth (Hz)':<18} {'Efficiency (bits/s/Hz)'}")

    for name in ["BASK", "BFSK", "BPSK"]:
        print(
            f"{name:<12} "
            f"{bandwidths[name]:<18.0f} "
            f"{efficiencies[name]:.4f}"
        )

    return efficiencies