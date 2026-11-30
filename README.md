# Digital Communication Simulator

A Python-based digital communication simulator developed for a Computer Networks course.

The project implements a complete digital transmission pipeline, from converting a text message into binary data to recovering the original message after transmission through a noisy channel.

It compares three digital modulation techniques under Additive White Gaussian Noise (AWGN), evaluating their Bit Error Rate (BER) and spectral efficiency.

## Project Objectives

The main objective is to investigate how different digital modulation techniques behave under Gaussian noise and understand the trade-offs between transmission reliability and bandwidth efficiency.

The following techniques are compared:

- **BASK (Binary Amplitude Shift Keying):** information is represented through changes in signal amplitude.
- **BFSK (Binary Frequency Shift Keying):** information is represented through changes in signal frequency.
- **BPSK (Binary Phase Shift Keying):** information is represented through changes in carrier phase.

All three techniques use the same Manchester line encoding and are evaluated under the same simulation conditions.

## Transmission Pipeline

The simulator implements the following stages:

1. **Source encoding:** converts an ASCII text message into binary bits.
2. **Line encoding:** applies Manchester encoding to represent each information bit using two chips.
3. **Modulation:** generates the corresponding BASK, BFSK, or BPSK waveform.
4. **Channel:** adds Additive White Gaussian Noise (AWGN) to simulate transmission interference.
5. **Demodulation:** processes the received waveform to estimate the transmitted chips.
6. **Decoding:** applies Manchester decoding to recover the original binary message.
7. **Evaluation:** calculates bit errors and BER, and compares the modulation techniques.

## Implemented Experiments

The program offers two independent experiments.

### Test 1 — Message Transmission

Allows the user to enter an ASCII message and select the channel SNR.

The message is transmitted using all three modulation techniques. The receiver attempts to reconstruct the original message.

The experiment displays:
- Original binary message.
- Manchester-encoded signal.
- Received message for each modulation technique.
- Number and positions of incorrectly recovered bits.
- BER for each technique.
- Comparison between clean transmitted and noisy received waveforms.

### Test 2 — Modulation Performance Comparison

Evaluates the three modulation techniques using randomly generated information bits over a range of SNR values.

The experiment generates:
- Simulated BER measurements.
- Theoretical BER curves for comparison.
- A BER comparison between BASK, BFSK, and BPSK.
- A spectral efficiency comparison.

The simulation uses 100,000 information bits per modulation technique and evaluates SNR values from -20 dB to -6 dB.

## Technologies

- Python
- NumPy
- Matplotlib

## Project Structure

```text
digital-communication-simulator/
│
├── main.py
├── config.py
├── source.py
├── encoder.py
├── modulation.py
├── channel.py
├── demodulation.py
├── metrics.py
├── visualization.py
│
├── results/
│   ├── test_1_message/
│   └── test_2_simulation/
│
├── README.md
└── .gitignore
```

Each module is responsible for a specific stage of the communication system, keeping the implementation organized and easier to understand.

## Requirements

- Python 3
- NumPy
- Matplotlib

## How to Run

Clone the repository:

```bash
git clone https://github.com/einvernici/digital-communication-simulator
cd digital-communication-simulator
```

Install dependencies:

```bash
python -m pip install numpy matplotlib
```

Run the simulator:

```bash
python main.py
```

The main menu provides two options:

1. Message transmission.
2. Modulation performance comparison.

Generated charts are automatically saved in the corresponding folders inside `results/`.

## Results and Analysis

The experiments allow the comparison of the three modulation techniques in terms of their resistance to noise and spectral efficiency.

The simulation results show that BPSK achieves a lower BER than BASK and BFSK under the modeled equal-energy conditions. BASK and BFSK exhibit similar BER performance in this implementation.

BASK and BPSK also have higher estimated spectral efficiency than BFSK under the bandwidth estimates used in the project.

These results illustrate the trade-off between reliability and bandwidth efficiency in digital communication systems.

## Academic Context

Developed as an individual practical project for a Computer Networks course, covering digital channel encoding, modulation, noisy transmission channels, demodulation, BER analysis, and spectral efficiency.