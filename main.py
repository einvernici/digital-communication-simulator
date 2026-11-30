import numpy as np
import matplotlib.pyplot as plt

from config import MESSAGE, DEMO_SNR, NUM_BITS_BER, SNR_VALUES

from source import text_to_bits, bits_to_text
from encoder import manchester_encode, manchester_decode

from modulation import (
    modulate_bask,
    modulate_bfsk,
    modulate_bpsk
)

from channel import add_awgn

from demodulation import (
    demodulate_bask,
    demodulate_bfsk,
    demodulate_bpsk
)

from metrics import (
    run_ber_experiment,
    calculate_theoretical_ber,
    calculate_spectral_efficiency
)

from visualization import (
    plot_encoding,
    plot_sampled_signals,
    plot_ber_validation,
    plot_ber_comparison,
    plot_spectral_efficiency
)

MODULATION_SCHEMES = {
    "BASK": (modulate_bask, demodulate_bask),
    "BFSK": (modulate_bfsk, demodulate_bfsk),
    "BPSK": (modulate_bpsk, demodulate_bpsk)
}



def run_message_test(message, snr_db):
    """Transmit a user-provided message using all modulation schemes."""

    bits = text_to_bits(message)
    chips = manchester_encode(bits)

    print("\n========== MESSAGE TRANSMISSION TEST ==========")
    print("Original message:", message)
    print("Binary message:", "".join(map(str, bits)))
    print("Number of information bits:", len(bits))
    print("Selected SNR:", snr_db, "dB")

    plot_encoding(bits, chips)

    waveforms = {}
   
    for index, (name, functions) in enumerate(MODULATION_SCHEMES.items()):

        modulator, demodulator = functions

        # Transmitter
        transmitted = modulator(chips)

        # Channel
        rng = np.random.default_rng(123 + index)
        received = add_awgn(transmitted, snr_db, rng)

        # Receiver
        soft_chips = demodulator(received)
        recovered_bits = manchester_decode(soft_chips)

        # Recover original message
        recovered_message = bits_to_text(recovered_bits)

        # Calculate errors
        error_positions = np.where(bits != recovered_bits)[0]
        errors = len(error_positions)
        ber = errors / len(bits)

        print(f"\n{name}:")
        print("Received message:", recovered_message)
        print("Correct recovery:", recovered_message == message)
        print("Bit errors:", errors)
        print(f"BER: {ber:.6f}")

        # Identify incorrect bits
        if errors > 0:
            print("\nIncorrect bits:")

            for position in error_positions:
                character_index = position // 8
                bit_position = position % 8

                print(
                    f"Bit {position + 1}: "
                    f"{bits[position]} -> {recovered_bits[position]} | "
                    f"Character {character_index + 1}: "
                    f"'{message[character_index]}' | "
                    f"Bit position in character: {bit_position + 1}"
                )
        else:
            print("No bit errors detected.")

        # Store waveforms for general visualization
        waveforms[name] = (transmitted, received, error_positions)

    # Plot all modulation techniques together
    plot_sampled_signals(waveforms)



def run_performance_test():

    print("\n========== MODULATION PERFORMANCE TEST ==========")
    print("Number of information bits:", f"{NUM_BITS_BER:,}")
    print("SNR values:", SNR_VALUES, "dB")

    # Run experimental BER calculation
    ber_results = run_ber_experiment(MODULATION_SCHEMES)

    # Calculate theoretical BER
    theoretical_results = calculate_theoretical_ber()

    # Calculate spectral efficiency
    efficiencies = calculate_spectral_efficiency()

    # Display and plot results
    plot_ber_validation(ber_results, theoretical_results)
    plot_ber_comparison(ber_results)
    plot_spectral_efficiency(efficiencies)

    plt.show()

def main():

    while True:

        print("\n====================================")
        print(" DIGITAL COMMUNICATION SIMULATOR")
        print("====================================")
        print("1 - Message transmission")
        print("2 - Modulation performance comparison")
        print("0 - Exit")

        option = input("\nChoose an option: ")

        if option == "1":

            message = input("\nEnter the message to transmit: ")

            try:
                message.encode("ascii")
            except UnicodeEncodeError:
                print("Error: Please enter an ASCII message.")
                continue

            snr_input = input("Enter the SNR in dB: ")

            try:
                snr_db = float(snr_input)
            except ValueError:
                print("Error: Please enter a valid SNR value.")
                continue

            run_message_test(message, snr_db)
            plt.show()

        elif option == "2":

            run_performance_test()

        elif option == "0":

            print("\nExiting simulator.")
            break

        else:

            print("\nInvalid option. Please choose 1, 2, or 0.")


if __name__ == "__main__":
    main()