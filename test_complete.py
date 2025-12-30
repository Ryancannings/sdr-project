import sys
sys.path.append('src')

from modulation import BPSKModulator
from channel import AWGNChannel
from demodulation import BPSKDemodulator
import numpy as np

# Parameters
test_bits = [0, 1, 1, 0, 1, 0, 1, 1, 0, 0]

print("="*50)
print("COMPLETE BPSK COMMUNICATION SYSTEM TEST")
print("="*50)
print(f"\nTransmitted bits: {test_bits}")

# Transmitter
mod = BPSKModulator(carrier_freq=1000, sample_rate=8000, symbol_rate=100)
signal, t = mod.modulate(test_bits)
print(f"\n--- MODULATION COMPLETE ---")

# Channel
channel = AWGNChannel(snr_db=10)
noisy_signal = channel.add_noise(signal)
print(f"\n--- NOISE ADDED ---")

# Receiver
demod = BPSKDemodulator(carrier_freq=1000, sample_rate=8000, symbol_rate=100)
received_bits = demod.demodulate(noisy_signal)
print(f"\n--- DEMODULATION COMPLETE ---")

# Compare
print(f"\n{'='*50}")
print(f"RESULTS:")
print(f"{'='*50}")
print(f"Transmitted: {test_bits}")
print(f"Received:    {list(received_bits)}")

errors = np.sum(np.array(test_bits) != received_bits)
print(f"\nBit errors: {errors} out of {len(test_bits)}")
print(f"Bit Error Rate: {errors/len(test_bits):.2%}")