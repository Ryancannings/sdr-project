import sys
sys.path.append('src')

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider
from modulation import BPSKModulator
from channel import AWGNChannel
from demodulation import BPSKDemodulator

# Initialize system
mod = BPSKModulator(carrier_freq=1000, sample_rate=8000, symbol_rate=100)
demod = BPSKDemodulator(carrier_freq=1000, sample_rate=8000, symbol_rate=100)

# Initial parameters
initial_snr = 10
initial_num_bits = 1000

# Generate initial bits
np.random.seed(42)
test_bits = np.random.randint(0, 2, initial_num_bits)

# Create figure with two subplots
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(14, 8))
plt.subplots_adjust(left=0.08, bottom=0.15, right=0.95, top=0.93, hspace=0.4)

# Function to update plots
def update(val):
    # Get slider values
    snr = snr_slider.val
    num_bits = int(bits_slider.val)
    
    # Generate new bits if count changed
    global test_bits
    if len(test_bits) != num_bits:
        test_bits = np.random.randint(0, 2, num_bits)
    
    # Modulate
    signal, t = mod.modulate(test_bits)
    
    # Add noise
    channel = AWGNChannel(snr)
    noisy_signal = channel.add_noise(signal)
    
    # Demodulate
    received_bits = demod.demodulate(noisy_signal)
    
    # Calculate errors
    errors = np.sum(test_bits != received_bits)
    ber = errors / num_bits
    
    # Update Plot 1: Signal comparison (first 5 symbols)
    samples_to_plot = min(400, len(t))
    ax1.clear()
    ax1.plot(t[:samples_to_plot], signal[:samples_to_plot], 
             'b-', label='Clean Signal', linewidth=2, alpha=0.7)
    ax1.plot(t[:samples_to_plot], noisy_signal[:samples_to_plot], 
             'orange', label=f'Noisy Signal (SNR={snr:.0f} dB)', linewidth=1.5, alpha=0.8)
    ax1.set_xlabel('Time (seconds)', fontsize=11)
    ax1.set_ylabel('Amplitude', fontsize=11)
    ax1.set_title('BPSK Modulated Signal: Clean vs Noisy', fontsize=13, fontweight='bold', pad=10)
    ax1.legend(loc='upper right', fontsize=10)
    ax1.grid(True, alpha=0.3)
    ax1.set_ylim(-2, 2)
    
    # Update Plot 2: Statistics
    ax2.clear()
    ax2.axis('off')
    
    stats_text = f"""
    PERFORMANCE STATISTICS
    ══════════════════════════════════════════════════════════════
    
    SNR:                    {snr:.1f} dB
    Total Bits:             {num_bits}
    Bit Errors:             {errors}
    Bit Error Rate (BER):   {ber:.6f}  ({ber*100:.4f}%)
    
    
    SYSTEM PARAMETERS
    ══════════════════════════════════════════════════════════════
    
    Carrier Frequency:      1000 Hz
    Sample Rate:            8000 Hz
    Symbol Rate:            100 symbols/sec
    Modulation Scheme:      BPSK (Binary Phase Shift Keying)
    """
    
    ax2.text(0.5, 0.5, stats_text, fontsize=11, family='monospace',
             verticalalignment='center', horizontalalignment='center',
             transform=ax2.transAxes,
             bbox=dict(boxstyle='round', facecolor='lightblue', alpha=0.3, pad=1.2))
    
    fig.canvas.draw_idle()

# Create sliders
slider_height = 0.03
slider_bottom = 0.05

ax_snr = plt.axes([0.15, slider_bottom + 0.04, 0.7, slider_height])
ax_bits = plt.axes([0.15, slider_bottom, 0.7, slider_height])

snr_slider = Slider(ax_snr, 'SNR (dB)', 0, 20, valinit=initial_snr, valstep=1, color='steelblue')
bits_slider = Slider(ax_bits, 'Number of Bits', 10, 10000, valinit=initial_num_bits, valstep=10, color='steelblue')

# Connect sliders to update function
snr_slider.on_changed(update)
bits_slider.on_changed(update)

# Initial update
update(None)

plt.suptitle('Interactive BPSK Modem Demonstration', fontsize=15, fontweight='bold')

plt.show()