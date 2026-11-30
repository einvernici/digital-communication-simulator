
import numpy as np


def manchester_encode(bits):
    """
    Encode each information bit using two Manchester chips.

    0 -> [-1, +1]
    1 -> [+1, -1]
    """

    first_chip = np.where(bits == 0, -1, 1)
    second_chip = np.where(bits == 0, 1, -1)

    return np.column_stack(
        (first_chip, second_chip)
    ).ravel()


def manchester_decode(soft_chips):
    """
    Decode pairs of soft Manchester measurements.

    The difference between the second and first chip
    determines the original information bit.
    """

    pairs = np.asarray(soft_chips).reshape(-1, 2)

    return (pairs[:, 1] - pairs[:, 0] < 0).astype(np.uint8)
