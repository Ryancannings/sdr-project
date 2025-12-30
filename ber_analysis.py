import sys
sys.path.append('src')

from modulation import BPSKModulator
from channel import AWGNChannel
from demodulation import BPSKDemodulator
import numpy as np
import matplotlib.pyplot as plt

# Test parameters
num_bits = 10000
snr_range = np.arange(0, 15, 1)  # 0 to 14 dB

# Generates random test bits
np.random.seed(42) 
test_bits = np.random.randint(0, 2, num_bits)

# Creates system components
mod = BPSKModulator(carrier_freq=1000, sample_rate=8000, symbol_rate=100)
demod = BPSKDemodulator(carrier_freq=1000, sample_rate=8000, symbol_rate=100)

# Tests at different SNR levels
ber_list = []

print("Testing BER vs SNR...")
print("-" * 40)

for snr in snr_range:
    # Modulate
    signal, _ = mod.modulate(test_bits)
    
    # Add noise
    channel = AWGNChannel(snr)
    noisy_signal = channel.add_noise(signal)
    
    # Demodulate
    received_bits = demod.demodulate(noisy_signal)
    
    # Calculate BER
    errors = np.sum(test_bits != received_bits)
    ber = errors / num_bits
    ber_list.append(ber)
    
    print(f"SNR = {snr:2d} dB: BER = {ber:.6f} ({errors} errors)")

# Theoretical BER for BPSK
from scipy.special import erfc

def theoretical_bpsk_ber(snr_db):
    snr_linear = 10**(snr_db / 10)
    return 0.5 * erfc(np.sqrt(snr_linear))

ber_theoretical = [theoretical_bpsk_ber(snr) for snr in snr_range]

# Plot results
plt.figure(figsize=(10, 6))
plt.semilogy(snr_range, ber_list, 'bo-', label='Simulated', markersize=8)
plt.semilogy(snr_range, ber_theoretical, 'r--', label='Theoretical', linewidth=2)
plt.xlabel('SNR (dB)', fontsize=12)
plt.ylabel('Bit Error Rate (BER)', fontsize=12)
plt.title('BPSK Performance: BER vs SNR', fontsize=14)
plt.grid(True, which='both', alpha=0.3)
plt.legend(fontsize=11)
plt.tight_layout()
plt.savefig('ber_curve.png', dpi=300)
plt.show()

print("\n" + "="*40)
print("Analysis complete! Plot saved as 'ber_curve.png'")