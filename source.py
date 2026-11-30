
import numpy as np


def text_to_bits(text):
    """
    Convert an ASCII string into an array of binary bits.
    """

    byte_array = np.frombuffer(
        text.encode("ascii"),
        dtype=np.uint8
    )

    return np.unpackbits(byte_array)


def bits_to_text(bits):
    """
    Convert an array of binary bits back into ASCII text.
    """

    bits = np.asarray(bits, dtype=np.uint8)

    if len(bits) % 8 != 0:
        raise ValueError(
            "The number of bits must be divisible by 8."
        )

    byte_array = np.packbits(bits)

    return byte_array.tobytes().decode(
        "ascii",
        errors="replace"
    )
