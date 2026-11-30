import numpy as np


def add_awgn(signal, snr_db, rng):
    """Add white Gaussian noise to a signal at the specified SNR."""

    # Calculate the average signal power
    signal_power = np.mean(signal ** 2)

    # Convert SNR from decibels to a linear scale
    snr_linear = 10 ** (snr_db / 10)

    # Calculate the required noise power
    noise_power = signal_power / snr_linear

    # Generate Gaussian noise
    noise = rng.normal(
        0,
        np.sqrt(noise_power),
        size=signal.shape
    )

    return signal + noise