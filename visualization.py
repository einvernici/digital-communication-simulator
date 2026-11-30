import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

# Results folders
RESULTS_DIR = Path(__file__).parent / "results"

TEST_1_DIR = RESULTS_DIR / "test_1_message"
TEST_2_DIR = RESULTS_DIR / "test_2_simulation"


def save_chart(fig, folder, filename):
    """Save a chart in the specified results folder."""

    folder.mkdir(parents=True, exist_ok=True)

    filepath = folder / filename

    fig.savefig(filepath, dpi=300, bbox_inches="tight")

    print(f"Chart saved: {filepath}")

from config import (
    SAMPLING_FREQUENCY,
    SAMPLES_PER_BIT,
    SAMPLES_PER_CHIP,
    CHIP_DURATION,
    SNR_VALUES,
    NUM_BITS_BER
)

def plot_encoding(bits, chips):
    fig, axes = plt.subplots(2, 1, figsize=(12, 5))

    axes[0].step(
        np.arange(len(bits)),
        bits,
        where="post"
    )
    axes[0].set_title("Original Binary Message")
    axes[0].set_ylabel("Bit")
    axes[0].set_ylim(-0.2, 1.2)
    axes[0].grid()

    axes[1].step(
        np.arange(len(chips)),
        chips,
        where="post"
    )
    axes[1].set_title("Manchester Encoded Signal")
    axes[1].set_ylabel("Chip")
    axes[1].set_xlabel("Chip Index")
    axes[1].set_ylim(-1.5, 1.5)
    axes[1].grid()

    plt.tight_layout()
    save_chart(fig, TEST_1_DIR, "encoding.png")

def plot_modulated_signals(waveforms):
    fig, axes = plt.subplots(3, 1, figsize=(12, 8))

    for ax, (name, signals) in zip(axes, waveforms.items()):
        transmitted, received = signals

        time = np.arange(len(transmitted)) / SAMPLING_FREQUENCY

        ax.plot(time, transmitted, label="Transmitted", linewidth=1)
        ax.plot(time, received, label="Received", alpha=0.5, linewidth=0.8)

        ax.set_title(f"{name} Signal")
        ax.set_ylabel("Amplitude")
        ax.grid()
        ax.legend()

    axes[-1].set_xlabel("Time (seconds)")
    plt.tight_layout()

def plot_ber_validation(ber_results, theoretical_results):

    for name in ["BASK", "BFSK", "BPSK"]:

        plt.figure(figsize=(8, 5))

        plt.semilogy(
            SNR_VALUES,
            ber_results[name],
            marker="o",
            label="Simulation"
        )

        plt.semilogy(
            SNR_VALUES,
            theoretical_results[name],
            linestyle="--",
            label="Theory"
        )

        plt.title(f"{name} - Simulated vs Theoretical BER")
        plt.xlabel("SNR (dB)")
        plt.ylabel("Bit Error Rate")
        plt.ylim(1e-6, 1)
        plt.grid(True, which="both")
        plt.legend()
        plt.tight_layout()
        save_chart(
        plt.gcf(),
        TEST_2_DIR,
        f"ber_validation_{name.lower()}.png"
        )

def plot_ber_comparison(ber_results):

    plt.figure(figsize=(9, 6))

    for name in ["BASK", "BFSK", "BPSK"]:

        plt.semilogy(
            SNR_VALUES,
            ber_results[name],
            marker="o",
            label=name
        )

    plt.title("BER Comparison Between Modulation Techniques")
    plt.xlabel("SNR (dB)")
    plt.ylabel("Bit Error Rate")
    plt.ylim(1e-6, 1)
    plt.grid(True, which="both")
    plt.legend()
    plt.tight_layout()
    save_chart(plt.gcf(), TEST_2_DIR, "ber_comparison.png")

    print("\n========== BER RESULTS ==========")
    print(f"{'SNR (dB)':<12} {'BASK':<12} {'BFSK':<12} {'BPSK':<12}")

    for i, snr in enumerate(SNR_VALUES):
        print(
            f"{snr:<12.0f} "
            f"{ber_results['BASK'][i]:<12.6f} "
            f"{ber_results['BFSK'][i]:<12.6f} "
            f"{ber_results['BPSK'][i]:<12.6f}"
        )

    print(f"\nNumber of information bits per modulation: {NUM_BITS_BER:,}")

def plot_spectral_efficiency(efficiencies):
    names = list(efficiencies.keys())
    values = list(efficiencies.values())

    plt.figure(figsize=(8, 5))
    plt.bar(names, values)

    plt.title("Spectral Efficiency Comparison")
    plt.xlabel("Modulation")
    plt.ylabel("Spectral Efficiency (bits/s/Hz)")
    plt.grid(axis="y")
    plt.tight_layout()
    save_chart(plt.gcf(), TEST_2_DIR, "spectral_efficiency.png")


def plot_sampled_signals(waveforms):

    fig, axes = plt.subplots(3, 1, figsize=(14, 10))

    for ax, (name, signals) in zip(axes, waveforms.items()):

        transmitted, received, error_positions = signals

        # Display the first half of the message
        samples_to_show = 200

        time = np.arange(samples_to_show) / SAMPLING_FREQUENCY

        # Original transmitted waveform
        ax.plot(
            time,
            transmitted[:samples_to_show],
            linestyle="--",
            label="Transmitted (clean)",
            alpha=0.7
        )

        # Actual received waveform after noise
        ax.plot(
            time,
            received[:samples_to_show],
            marker="o",
            markersize=2,
            markevery=1,
            linewidth=0.8,
            label="Received (noisy)"
        )

        ax.set_title(f"{name} - Received Waveform (First Half)")
        ax.set_ylabel("Amplitude")
        ax.grid()
        ax.legend()

    axes[-1].set_xlabel("Time (seconds)")

    plt.tight_layout()
    save_chart(fig, TEST_1_DIR, "sampled_signals.png")
