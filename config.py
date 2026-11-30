
import numpy as np

# ============================================================
# 1. MESSAGE CONFIGURATION
# ============================================================

MESSAGE = "HELLO WORLD"


# ============================================================
# 2. SAMPLING CONFIGURATION
# ============================================================

BIT_DURATION = 0.001          # 1 ms per information bit
SAMPLES_PER_BIT = 100

SAMPLES_PER_CHIP = SAMPLES_PER_BIT // 2

SAMPLING_FREQUENCY = SAMPLES_PER_BIT / BIT_DURATION


# ============================================================
# 3. ENCODING CONFIGURATION
# ============================================================

CHIP_DURATION = BIT_DURATION / 2
CHIP_RATE = 1 / CHIP_DURATION

BIT_RATE = 1 / BIT_DURATION


# ============================================================
# 4. MODULATION CONFIGURATION
# ============================================================

AMPLITUDE = 1.0

ASK_AMPLITUDE = np.sqrt(2)

CARRIER_FREQUENCY = 10000

FREQUENCY_0 = 10000
FREQUENCY_1 = 12000


# ============================================================
# 5. EXPERIMENT CONFIGURATION
# ============================================================

DEMO_SNR = -10

SNR_VALUES = np.arange(-20, -5, 2)

NUM_BITS_BER = 100_000

CHUNK_BITS = 5_000


# ============================================================
# 6. REFERENCE SIGNALS
# ============================================================

CHIP_TIME = (
    np.arange(SAMPLES_PER_CHIP) / SAMPLING_FREQUENCY
)

CARRIER = np.cos(
    2 * np.pi * CARRIER_FREQUENCY * CHIP_TIME
)

CARRIER_0 = np.cos(
    2 * np.pi * FREQUENCY_0 * CHIP_TIME
)

CARRIER_1 = np.cos(
    2 * np.pi * FREQUENCY_1 * CHIP_TIME
)
