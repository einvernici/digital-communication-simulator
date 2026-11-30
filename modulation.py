import numpy as np

from config import AMPLITUDE, ASK_AMPLITUDE, CARRIER, CARRIER_0, CARRIER_1


def modulate_bask(chips):
    """Modulate chips using Binary Amplitude Shift Keying (OOK)."""
    amplitudes = np.where(chips > 0, ASK_AMPLITUDE, 0.0)
    return (amplitudes[:, None] * CARRIER[None, :]).ravel()


def modulate_bfsk(chips):
    """Modulate chips using Binary Frequency Shift Keying."""
    waveforms = np.where(
        chips[:, None] > 0,
        CARRIER_1[None, :],
        CARRIER_0[None, :]
    )
    return (AMPLITUDE * waveforms).ravel()


def modulate_bpsk(chips):
    """Modulate chips using Binary Phase Shift Keying."""
    return (AMPLITUDE * chips[:, None] * CARRIER[None, :]).ravel()