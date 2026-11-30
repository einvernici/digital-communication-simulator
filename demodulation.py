import numpy as np

from config import (
    SAMPLES_PER_CHIP,
    ASK_AMPLITUDE,
    CARRIER,
    CARRIER_0,
    CARRIER_1
)


def demodulate_bask(received_signal):
    """Demodulate a BASK signal using correlation."""

    received_chips = received_signal.reshape(-1, SAMPLES_PER_CHIP)

    correlations = received_chips @ CARRIER

    threshold = ASK_AMPLITUDE * np.sum(CARRIER ** 2) / 2

    return correlations - threshold


def demodulate_bfsk(received_signal):
    """Demodulate a BFSK signal using two correlators."""

    received_chips = received_signal.reshape(-1, SAMPLES_PER_CHIP)

    correlation_0 = received_chips @ CARRIER_0
    correlation_1 = received_chips @ CARRIER_1

    return correlation_1 - correlation_0


def demodulate_bpsk(received_signal):
    """Demodulate a BPSK signal using correlation."""

    received_chips = received_signal.reshape(-1, SAMPLES_PER_CHIP)

    return received_chips @ CARRIER