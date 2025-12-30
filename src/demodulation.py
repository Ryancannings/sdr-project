import numpy as np
from scipy import signal

class BPSKDemodulator:
    """Recovers bits from BPSK signal"""
    
    def __init__(self, carrier_freq, sample_rate, symbol_rate):
        """
        Parameters:
        - carrier_freq: frequency of the carrier wave (Hz)
        - sample_rate: samples per second (Hz)
        - symbol_rate: symbols per second
        """
        self.fc = carrier_freq
        self.fs = sample_rate
        self.symbol_rate = symbol_rate
        self.samples_per_symbol = int(sample_rate / symbol_rate)

    def demodulate(self, received_signal):
        """
        Recover bits from BPSK signal
        
        Parameters:
        - received_signal: the noisy modulated signal
        
        Returns:
        - bits: recovered bits (0s and 1s)
        """
        # Step 1: Generate local carrier (same as transmitter)
        t = np.arange(len(received_signal)) / self.fs
        carrier = np.cos(2 * np.pi * self.fc * t)
        
        # Step 2: Multiply received signal by local carrier
        demod = received_signal * carrier
        
        # Step 3: Low-pass filter to remove high-frequency component
        sos = signal.butter(4, self.symbol_rate, 'low', fs=self.fs, output='sos')
        filtered = signal.sosfilt(sos, demod)
        
        # Step 4: Sample at symbol times (middle of each symbol period)
        samples = filtered[self.samples_per_symbol//2::self.samples_per_symbol]
        
        # Step 5: Decision - positive values → bit 1, negative → bit 0
        bits = (samples > 0).astype(int)
        
        return bits