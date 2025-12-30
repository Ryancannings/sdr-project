# BPSK Communication System

A software implementation of Binary Phase Shift Keying (BPSK) modulation built from scratch in Python. This project simulates how digital data gets transmitted through noisy channels and demonstrates the fundamentals of wireless communication.

## What This Does

Takes binary data (0s and 1s), modulates it onto a carrier wave, adds realistic noise, then recovers the original bits. This is similar to how WiFi or cellular networks transmit data.

![BER Performance](ber_curve.png)

The plot shows how system performance degrades as noise increases - exactly matching communication theory predictions.

## Quick Start
```bash
# Install dependencies
pip install numpy scipy matplotlib

# Run a simple test
python test_complete.py

# See performance across different noise levels
python ber_analysis.py

# Try the interactive demo
python interactive_demo.py
```

## How It Works

**Transmitter** converts bits to phase-shifted signals:
- Bit 0 → inverted wave (180° phase)
- Bit 1 → normal wave (0° phase)

**Channel** adds Gaussian noise to simulate real-world interference.

**Receiver** detects phase shifts and recovers the original bits using coherent demodulation and filtering.

System runs at 1000 Hz carrier, 8000 Hz sampling, 100 symbols/sec.

## What I Learned

This project helped me understand:
- How digital modulation actually works (not just theory)
- Why coherent detection matters for demodulation
- The relationship between SNR and bit error rate
- How to validate implementations against theoretical models

At SNR = 10 dB, the system achieves near-perfect bit recovery. Drop it to 5 dB and errors start appearing - you can see this in real-time with the interactive demo.

## Project Structure
```
src/
  modulation.py     - BPSK modulator
  channel.py        - Noise model
  demodulation.py   - Coherent demodulator
test_complete.py    - End-to-end test
ber_analysis.py     - Performance evaluation
interactive_demo.py - Real-time visualization
```

## Why BPSK?

BPSK is the simplest digital modulation scheme - 1 bit per symbol. It's robust against noise but not very efficient. Real systems use QPSK (2 bits/symbol) or higher-order schemes, but BPSK is the best starting point for understanding the fundamentals.

## Extensions I'm Considering

- QPSK implementation for comparison
- Pulse shaping with raised cosine filters
- Integration with actual SDR hardware (RTL-SDR or USRP)

## Built With

Python, NumPy, SciPy, Matplotlib

Developed as part of learning software-defined radio concepts and preparing for research opportunities in wireless communication.

---

**Ryan Cannings** | Electrical Engineering | University of Florida